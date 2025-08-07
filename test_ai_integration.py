#!/usr/bin/env python3
"""
Test Script for CodeGenius AI Integration
Tests the AI integration module and enhanced Flask application
"""

import os
import sys
import requests
import json
import time

def print_separator(title):
    """Print a formatted separator with title"""
    print("\n" + "=" * 60)
    print(f" {title}")
    print("=" * 60)

def print_success(message):
    """Print a success message"""
    print(f"✅ {message}")

def print_error(message):
    """Print an error message"""
    print(f"❌ {message}")

def print_info(message):
    """Print an info message"""
    print(f"ℹ️  {message}")

def test_ai_module():
    """Test the AI integration module directly"""
    print_separator("Testing AI Integration Module")
    
    try:
        # Import AI module
        from ai_integration import AICodeGenerator, AIConfig
        
        # Check configuration
        config = AIConfig()
        if not config.validate_groq_key():
            print_error("GROQ_API_KEY not set. Skipping AI module tests.")
            return False
        
        print_success("AI configuration loaded successfully")
        
        # Initialize AI generator
        ai_generator = AICodeGenerator(config.get_groq_key())
        print_success("AI Code Generator initialized")
        
        # Test code generation
        print_info("Testing code generation...")
        response = ai_generator.generate_code(
            problem_description="Implement a simple sorting algorithm",
            algorithm_type="sorting",
            programming_language="python",
            difficulty_level="easy"
        )
        
        print_success(f"Generated algorithm: {response.algorithm_name}")
        print_success(f"Time complexity: {response.time_complexity}")
        print_success(f"Space complexity: {response.space_complexity}")
        print_success(f"Test cases: {len(response.test_cases)}")
        print_success(f"Optimization tips: {len(response.optimization_tips)}")
        
        # Test complexity analysis
        print_info("Testing complexity analysis...")
        complexity = ai_generator.analyze_complexity("QuickSort", "sorting")
        print_success(f"Best case: {complexity.best_case}")
        print_success(f"Average case: {complexity.average_case}")
        print_success(f"Worst case: {complexity.worst_case}")
        
        # Test visualization generation
        print_info("Testing visualization generation...")
        visualization = ai_generator.generate_visualization(
            "BubbleSort",
            "sorting",
            [5, 2, 9, 1, 5, 6]
        )
        print_success(f"Visualization steps: {len(visualization.steps)}")
        print_success(f"Initial state: {visualization.initial_state}")
        print_success(f"Final state: {visualization.final_state}")
        
        return True
        
    except Exception as e:
        print_error(f"AI module test failed: {e}")
        return False

def test_enhanced_api():
    """Test the enhanced Flask API with AI integration"""
    print_separator("Testing Enhanced Flask API")
    
    base_url = "http://localhost:5000"
    
    try:
        # Test API status
        print_info("Testing API status...")
        response = requests.get(f"{base_url}/api/ai-status")
        if response.status_code == 200:
            status = response.json()
            print_success(f"API Status: {status['status']}")
            print_success(f"AI Enabled: {status['ai_enabled']}")
            print_success(f"Groq API Key Set: {status['groq_api_key_set']}")
        else:
            print_error(f"API status check failed: {response.status_code}")
            return False
        
        # Test AI-powered code generation
        print_info("Testing AI-powered code generation...")
        code_data = {
            "problem": "Implement an efficient sorting algorithm for large datasets",
            "algorithmType": "sorting",
            "language": "python",
            "difficulty": "medium",
            "additionalRequirements": "Must handle duplicates efficiently"
        }
        
        response = requests.post(f"{base_url}/api/generate-code", json=code_data)
        if response.status_code == 200:
            result = response.json()
            print_success(f"Generated algorithm: {result['algorithm']}")
            print_success(f"AI Generated: {result.get('ai_generated', False)}")
            print_success(f"Language: {result['language']}")
            print_success(f"Complexity: {result['complexity']}")
        else:
            print_error(f"Code generation failed: {response.status_code}")
            return False
        
        # Test enhanced complexity analysis
        print_info("Testing enhanced complexity analysis...")
        complexity_data = {
            "algorithm": "MergeSort"
        }
        
        response = requests.post(f"{base_url}/api/time-complexity", json=complexity_data)
        if response.status_code == 200:
            result = response.json()
            print_success(f"Complexity analysis successful")
            print_success(f"AI Generated: {result.get('ai_generated', False)}")
            print_success(f"Best case: {result['complexity']['best_time']}")
            print_success(f"Average case: {result['complexity']['average_time']}")
            print_success(f"Worst case: {result['complexity']['worst_time']}")
        else:
            print_error(f"Complexity analysis failed: {response.status_code}")
            return False
        
        # Test AI-generated visualization
        print_info("Testing AI-generated visualization...")
        viz_data = {
            "algorithm": "QuickSort",
            "sample_data": [64, 34, 25, 12, 22, 11, 90]
        }
        
        response = requests.post(f"{base_url}/api/code-visualization", json=viz_data)
        if response.status_code == 200:
            result = response.json()
            print_success(f"Visualization generation successful")
            print_success(f"AI Generated: {result.get('ai_generated', False)}")
            print_success(f"Initial array: {result['visualization_data']['initial_array']}")
            print_success(f"Steps: {len(result['visualization_data']['steps'])}")
        else:
            print_error(f"Visualization generation failed: {response.status_code}")
            return False
        
        # Test conversation history
        print_info("Testing conversation history...")
        response = requests.get(f"{base_url}/api/conversation-history")
        if response.status_code == 200:
            result = response.json()
            print_success(f"Conversation history retrieved")
            print_success(f"Total messages: {result['total_messages']}")
        else:
            print_error(f"Conversation history failed: {response.status_code}")
            return False
        
        return True
        
    except requests.exceptions.ConnectionError:
        print_error("Could not connect to Flask server. Make sure it's running.")
        return False
    except Exception as e:
        print_error(f"API test failed: {e}")
        return False

def test_fallback_functionality():
    """Test fallback functionality when AI is not available"""
    print_separator("Testing Fallback Functionality")
    
    base_url = "http://localhost:5000"
    
    try:
        # Test sample problems endpoint
        print_info("Testing sample problems...")
        response = requests.get(f"{base_url}/api/sample-problems")
        if response.status_code == 200:
            result = response.json()
            print_success(f"Sample problems retrieved: {len(result['problems'])}")
            for problem in result['problems']:
                print(f"  - {problem['title']} ({problem['difficulty']})")
        else:
            print_error(f"Sample problems failed: {response.status_code}")
            return False
        
        return True
        
    except Exception as e:
        print_error(f"Fallback test failed: {e}")
        return False

def main():
    """Run all tests"""
    print("🧪 CodeGenius AI Integration Test Suite")
    print("This script tests the AI integration features")
    
    # Check if Flask server is running
    print_info("Checking if Flask server is running...")
    try:
        response = requests.get("http://localhost:5000/api/ai-status", timeout=5)
        print_success("Flask server is running")
    except:
        print_error("Flask server is not running. Please start it with: python app_with_ai.py")
        print_info("You can still test the AI module directly")
    
    # Test results
    results = []
    
    # Test AI module
    print_separator("AI Module Tests")
    ai_module_success = test_ai_module()
    results.append(("AI Module", ai_module_success))
    
    # Test enhanced API
    print_separator("Enhanced API Tests")
    api_success = test_enhanced_api()
    results.append(("Enhanced API", api_success))
    
    # Test fallback functionality
    print_separator("Fallback Tests")
    fallback_success = test_fallback_functionality()
    results.append(("Fallback Functionality", fallback_success))
    
    # Summary
    print_separator("Test Summary")
    total_tests = len(results)
    passed_tests = sum(1 for _, success in results if success)
    
    for test_name, success in results:
        status = "✅ PASSED" if success else "❌ FAILED"
        print(f"{test_name}: {status}")
    
    print(f"\nOverall: {passed_tests}/{total_tests} tests passed")
    
    if passed_tests == total_tests:
        print_success("All tests passed! AI integration is working correctly.")
    else:
        print_error("Some tests failed. Check the output above for details.")
    
    # Recommendations
    print_separator("Recommendations")
    if not ai_module_success:
        print_info("1. Set your GROQ_API_KEY environment variable")
        print_info("2. Get a Groq API key from: https://console.groq.com/")
        print_info("3. Install dependencies: pip install -r requirements.txt")
    
    if not api_success:
        print_info("1. Start the Flask server: python app_with_ai.py")
        print_info("2. Make sure the server is running on http://localhost:5000")
    
    print_info("For more information, see AI_INTEGRATION_README.md")

if __name__ == "__main__":
    main() 