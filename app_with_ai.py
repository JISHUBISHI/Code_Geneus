"""
Enhanced Flask Application with AI Integration
Integrates LangChain and Groq LLM for intelligent code generation
"""

from flask import Flask, render_template, request, jsonify
import json
import os
from datetime import datetime
import logging

# Import AI integration
from ai_integration import AICodeGenerator, AIConfig, CodeGenerationRequest

# Import centralized configuration
from config import config as api_config, get_api_key, is_api_enabled

# Configure logging
logging.basicConfig(level=logging.INFO)
logger = logging.getLogger(__name__)

app = Flask(__name__)

# Global AI generator instance
ai_generator = None

def initialize_ai():
    """Initialize the AI code generator"""
    global ai_generator
    
    try:
        # Check if any AI provider is available
        available_apis = api_config.list_available_apis()
        enabled_apis = [api for api, enabled in available_apis.items() if enabled]
        
        if enabled_apis:
            # Use the first available API (default to groq)
            default_provider = api_config.get_ai_setting("default_provider", "groq")
            if default_provider in enabled_apis:
                provider = default_provider
            else:
                provider = enabled_apis[0]
            
            api_key = get_api_key(provider)
            if api_key:
                ai_generator = AICodeGenerator(api_key, provider)
                logger.info(f"✅ AI Code Generator initialized with {provider}")
                return True
        
        logger.warning("⚠️ No AI API keys configured. AI features will be disabled.")
        logger.info("💡 Set up API keys using: python config.py")
        return False
    except Exception as e:
        logger.error(f"❌ Failed to initialize AI: {e}")
        return False

# Initialize AI on startup
ai_enabled = initialize_ai()

@app.route('/')
def index():
    return render_template('index.html')

@app.route('/api/generate-code', methods=['POST'])
def generate_code():
    """Enhanced code generation with AI integration"""
    try:
        data = request.get_json()
        problem_description = data.get('problem', '').strip()
        algorithm_type = data.get('algorithmType', 'sorting').lower()
        language = data.get('language', 'python').lower()
        difficulty = data.get('difficulty', 'medium').lower()
        
        if not problem_description:
            return jsonify({'error': 'Problem description is required'}), 400
        
        # Use AI if available, otherwise fallback to predefined algorithms
        if ai_enabled and ai_generator:
            try:
                logger.info(f"🤖 Using AI to generate code for: {problem_description}")
                
                # Generate code using AI
                ai_response = ai_generator.generate_code(
                    problem_description=problem_description,
                    algorithm_type=algorithm_type,
                    programming_language=language,
                    difficulty_level=difficulty,
                    additional_requirements=data.get('additionalRequirements')
                )
                
                # Convert AI response to API format
                response = {
                    'success': True,
                    'algorithm': ai_response.algorithm_name,
                    'description': ai_response.explanation,
                    'code': ai_response.code_implementation,
                    'complexity': {
                        'best_time': ai_response.time_complexity.get('best_case', 'O(1)'),
                        'average_time': ai_response.time_complexity.get('average_case', 'O(n)'),
                        'worst_time': ai_response.time_complexity.get('worst_case', 'O(n²)'),
                        'space': ai_response.space_complexity
                    },
                    'language': language,
                    'difficulty': difficulty,
                    'generated_at': datetime.now().isoformat(),
                    'ai_generated': True,
                    'test_cases': ai_response.test_cases,
                    'optimization_tips': ai_response.optimization_tips
                }
                
                # Add visualization data if available
                if ai_response.visualization_data:
                    response['visualization_data'] = ai_response.visualization_data
                
                logger.info(f"✅ AI generated code for {ai_response.algorithm_name}")
                return jsonify(response)
                
            except Exception as ai_error:
                logger.error(f"❌ AI generation failed: {ai_error}")
                # Fallback to predefined algorithms
                logger.info("🔄 Falling back to predefined algorithms")
        
        # Fallback to predefined algorithms (existing logic)
        return generate_code_fallback(data)
        
    except Exception as e:
        logger.error(f"❌ Error in code generation: {e}")
        return jsonify({'error': str(e)}), 500

def generate_code_fallback(data):
    """Fallback code generation using predefined algorithms"""
    problem_description = data.get('problem', '').lower()
    algorithm_type = data.get('algorithmType', 'sorting').lower()
    language = data.get('language', 'python').lower()
    difficulty = data.get('difficulty', 'medium').lower()
    
    # Simple keyword matching to determine algorithm
    algorithm_key = None
    
    if 'quick' in problem_description or 'quicksort' in problem_description:
        algorithm_key = 'quicksort'
    elif 'merge' in problem_description or 'mergesort' in problem_description:
        algorithm_key = 'mergesort'
    elif 'bubble' in problem_description or 'bubblesort' in problem_description:
        algorithm_key = 'bubblesort'
    elif 'binary' in problem_description or 'search' in problem_description:
        algorithm_key = 'binary_search'
    elif 'dijkstra' in problem_description or 'shortest path' in problem_description:
        algorithm_key = 'dijkstra'
    elif 'knapsack' in problem_description or 'knapsack' in problem_description:
        algorithm_key = 'knapsack'
    else:
        # Default based on algorithm type
        if algorithm_type == 'sorting':
            algorithm_key = 'quicksort'
        elif algorithm_type == 'searching':
            algorithm_key = 'binary_search'
        elif algorithm_type == 'graph':
            algorithm_key = 'dijkstra'
        elif algorithm_type == 'dynamic programming':
            algorithm_key = 'knapsack'
        else:
            algorithm_key = 'quicksort'
    
    # Get algorithm data from predefined database
    from app import ALGORITHMS  # Import from original app
    
    algorithm_data = None
    for category in ALGORITHMS.values():
        if algorithm_key in category:
            algorithm_data = category[algorithm_key]
            break
    
    if not algorithm_data:
        return jsonify({'error': 'Algorithm not found'}), 404
    
    # Generate response
    response = {
        'success': True,
        'algorithm': algorithm_data['name'],
        'description': algorithm_data['description'],
        'code': algorithm_data['code'],
        'complexity': algorithm_data['complexity'],
        'language': language,
        'difficulty': difficulty,
        'generated_at': datetime.now().isoformat(),
        'ai_generated': False
    }
    
    # Add visualization data if available
    if 'visualization_data' in algorithm_data:
        response['visualization_data'] = algorithm_data['visualization_data']
    
    return jsonify(response)

@app.route('/api/time-complexity', methods=['POST'])
def get_time_complexity():
    """Enhanced time complexity analysis with AI"""
    try:
        data = request.get_json()
        algorithm_name = data.get('algorithm', '').lower()
        
        # Use AI if available
        if ai_enabled and ai_generator:
            try:
                logger.info(f"🤖 Using AI to analyze complexity for: {algorithm_name}")
                
                # Determine algorithm type from name
                algorithm_type = "sorting"  # Default
                if "search" in algorithm_name:
                    algorithm_type = "searching"
                elif "dijkstra" in algorithm_name or "graph" in algorithm_name:
                    algorithm_type = "graph"
                elif "knapsack" in algorithm_name or "dp" in algorithm_name:
                    algorithm_type = "dynamic_programming"
                
                # Analyze complexity using AI
                ai_complexity = ai_generator.analyze_complexity(algorithm_name, algorithm_type)
                
                response = {
                    'success': True,
                    'complexity': {
                        'best_time': ai_complexity.best_case,
                        'average_time': ai_complexity.average_case,
                        'worst_time': ai_complexity.worst_case,
                        'space': ai_complexity.space_complexity
                    },
                    'complexity_classes': ['O(1)', 'O(log n)', 'O(n)', 'O(n log n)', 'O(n²)', 'O(2ⁿ)', 'O(n!)'],
                    'complexity_values': [1, 5, 10, 20, 100, 1000, 10000],
                    'input_sizes': ai_complexity.comparison_data.get('input_sizes', [1, 10, 100, 1000, 10000]),
                    'algorithm_complexity': ai_complexity.comparison_data.get('algorithm_complexity', [0, 10, 100, 1000, 10000]),
                    'algorithm_name': algorithm_name,
                    'ai_generated': True,
                    'explanation': ai_complexity.explanation
                }
                
                logger.info(f"✅ AI analyzed complexity for {algorithm_name}")
                return jsonify(response)
                
            except Exception as ai_error:
                logger.error(f"❌ AI complexity analysis failed: {ai_error}")
                # Fallback to predefined analysis
                logger.info("🔄 Falling back to predefined complexity analysis")
        
        # Fallback to predefined complexity analysis
        return get_time_complexity_fallback(data)
        
    except Exception as e:
        logger.error(f"❌ Error in complexity analysis: {e}")
        return jsonify({'error': str(e)}), 500

def get_time_complexity_fallback(data):
    """Fallback complexity analysis using predefined data"""
    algorithm_name = data.get('algorithm', '').lower()
    
    # Find algorithm complexity data
    from app import ALGORITHMS  # Import from original app
    
    complexity_data = None
    for category in ALGORITHMS.values():
        for key, algorithm in category.items():
            if algorithm_name.lower() in algorithm['name'].lower() or key in algorithm_name.lower():
                complexity_data = algorithm['complexity']
                break
        if complexity_data:
            break
    
    if not complexity_data:
        return jsonify({'error': 'Algorithm not found'}), 404
    
    # Generate complexity comparison data
    complexity_classes = ['O(1)', 'O(log n)', 'O(n)', 'O(n log n)', 'O(n²)', 'O(2ⁿ)', 'O(n!)']
    complexity_values = [1, 5, 10, 20, 100, 1000, 10000]
    
    # Create comparison data for different input sizes
    input_sizes = [1, 10, 100, 1000, 10000]
    
    # Determine which complexity class the algorithm belongs to
    avg_complexity = complexity_data['average_time']
    if 'n log n' in avg_complexity:
        algorithm_complexity = [0, 10, 200, 3000, 40000]
    elif 'n²' in avg_complexity:
        algorithm_complexity = [0, 100, 10000, 1000000, 100000000]
    elif 'log n' in avg_complexity:
        algorithm_complexity = [0, 1, 2, 3, 4]
    elif 'n' in avg_complexity:
        algorithm_complexity = [0, 10, 100, 1000, 10000]
    else:
        algorithm_complexity = [0, 1, 1, 1, 1]
    
    response = {
        'success': True,
        'complexity': complexity_data,
        'complexity_classes': complexity_classes,
        'complexity_values': complexity_values,
        'input_sizes': input_sizes,
        'algorithm_complexity': algorithm_complexity,
        'algorithm_name': algorithm_name,
        'ai_generated': False
    }
    
    return jsonify(response)

@app.route('/api/code-visualization', methods=['POST'])
def get_code_visualization():
    """Enhanced code visualization with AI"""
    try:
        data = request.get_json()
        algorithm_name = data.get('algorithm', '').lower()
        sample_data = data.get('sample_data', [5, 2, 9, 1, 5, 6])
        
        # Use AI if available
        if ai_enabled and ai_generator:
            try:
                logger.info(f"🤖 Using AI to generate visualization for: {algorithm_name}")
                
                # Determine algorithm type from name
                algorithm_type = "sorting"  # Default
                if "search" in algorithm_name:
                    algorithm_type = "searching"
                elif "dijkstra" in algorithm_name or "graph" in algorithm_name:
                    algorithm_type = "graph"
                elif "knapsack" in algorithm_name or "dp" in algorithm_name:
                    algorithm_type = "dynamic_programming"
                
                # Generate visualization using AI
                ai_visualization = ai_generator.generate_visualization(
                    algorithm_name, 
                    algorithm_type, 
                    sample_data
                )
                
                response = {
                    'success': True,
                    'visualization_data': {
                        'initial_array': ai_visualization.initial_state,
                        'steps': ai_visualization.steps
                    },
                    'algorithm_name': algorithm_name,
                    'ai_generated': True
                }
                
                logger.info(f"✅ AI generated visualization for {algorithm_name}")
                return jsonify(response)
                
            except Exception as ai_error:
                logger.error(f"❌ AI visualization generation failed: {ai_error}")
                # Fallback to predefined visualization
                logger.info("🔄 Falling back to predefined visualization")
        
        # Fallback to predefined visualization
        return get_code_visualization_fallback(data)
        
    except Exception as e:
        logger.error(f"❌ Error in visualization generation: {e}")
        return jsonify({'error': str(e)}), 500

def get_code_visualization_fallback(data):
    """Fallback visualization using predefined data"""
    algorithm_name = data.get('algorithm', '').lower()
    
    # Find algorithm visualization data
    from app import ALGORITHMS  # Import from original app
    
    visualization_data = None
    for category in ALGORITHMS.values():
        for key, algorithm in category.items():
            if algorithm_name.lower() in algorithm['name'].lower() or key in algorithm_name.lower():
                if 'visualization_data' in algorithm:
                    visualization_data = algorithm['visualization_data']
                break
        if visualization_data:
            break
    
    if not visualization_data:
        # Generate basic visualization data
        visualization_data = {
            'initial_array': [5, 2, 9, 1, 5, 6],
            'steps': [
                {
                    'description': 'Initial array',
                    'array': [5, 2, 9, 1, 5, 6],
                    'pivot': None,
                    'comparisons': []
                },
                {
                    'description': 'Array is now sorted!',
                    'array': [1, 2, 5, 5, 6, 9],
                    'pivot': None,
                    'comparisons': []
                }
            ]
        }
    
    response = {
        'success': True,
        'visualization_data': visualization_data,
        'algorithm_name': algorithm_name,
        'ai_generated': False
    }
    
    return jsonify(response)

@app.route('/api/sample-problems')
def get_sample_problems():
    """Get sample problems"""
    problems = [
        {
            'title': 'Dijkstra\'s Algorithm',
            'description': 'Find the shortest path between nodes in a graph with non-negative edge weights.',
            'difficulty': 'Medium',
            'category': 'Graph Algorithm',
            'algorithm_type': 'graph'
        },
        {
            'title': 'Knapsack Problem',
            'description': 'Optimally pack items into a knapsack without exceeding weight capacity.',
            'difficulty': 'Hard',
            'category': 'Dynamic Programming',
            'algorithm_type': 'dynamic_programming'
        },
        {
            'title': 'Binary Search Tree',
            'description': 'Implement insertion, deletion and traversal operations on a BST.',
            'difficulty': 'Easy',
            'category': 'Data Structures',
            'algorithm_type': 'searching'
        }
    ]
    
    return jsonify({'problems': problems})

@app.route('/api/ai-status')
def get_ai_status():
    """Get AI integration status"""
    available_apis = api_config.list_available_apis()
    enabled_apis = [api for api, enabled in available_apis.items() if enabled]
    
    return jsonify({
        'ai_enabled': ai_enabled,
        'available_apis': enabled_apis,
        'all_apis': available_apis,
        'default_provider': api_config.get_ai_setting("default_provider", "groq"),
        'status': 'active' if ai_enabled else 'disabled'
    })

@app.route('/api/conversation-history')
def get_conversation_history():
    """Get conversation history from AI"""
    if ai_enabled and ai_generator:
        try:
            history = ai_generator.get_conversation_history()
            return jsonify({
                'success': True,
                'history': history,
                'total_messages': len(history)
            })
        except Exception as e:
            return jsonify({'error': str(e)}), 500
    else:
        return jsonify({'error': 'AI not available'}), 503

@app.route('/api/clear-conversation', methods=['POST'])
def clear_conversation():
    """Clear conversation history"""
    if ai_enabled and ai_generator:
        try:
            ai_generator.clear_memory()
            return jsonify({'success': True, 'message': 'Conversation history cleared'})
        except Exception as e:
            return jsonify({'error': str(e)}), 500
    else:
        return jsonify({'error': 'AI not available'}), 503

if __name__ == '__main__':
    print("🚀 Starting CodeGenius with AI Integration...")
    print(f"🤖 AI Status: {'Enabled' if ai_enabled else 'Disabled'}")
    if ai_enabled:
                    print("✅ AI integration active (Groq default)")
    else:
        print("⚠️ Set API keys using: python manage_apis.py setup")
    
    app.run(debug=True, host='0.0.0.0', port=5000) 