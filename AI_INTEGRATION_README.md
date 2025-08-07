# CodeGenius AI Integration Guide

## 🤖 Overview

This guide explains how to set up and use the AI integration features in CodeGenius, which uses **LangChain** and **Groq LLM** for intelligent code generation, complexity analysis, and algorithm visualization.

## 🚀 Features

### AI-Powered Code Generation
- **Intelligent Algorithm Selection**: Automatically detects algorithm type from problem descriptions
- **Multi-Language Support**: Generate code in Python, C++, Java, JavaScript
- **Optimized Solutions**: Production-ready code with detailed comments and explanations
- **Test Cases**: Comprehensive test cases with input/output examples
- **Optimization Tips**: AI-generated suggestions for improving performance

### Enhanced Complexity Analysis
- **Detailed Analysis**: Best, average, and worst-case time complexity
- **Space Complexity**: Memory usage analysis
- **Comparison Charts**: Interactive visualizations comparing different complexity classes
- **Educational Explanations**: Detailed explanations of why certain complexities occur

### Advanced Visualization
- **Step-by-Step Animation**: AI-generated visualization data for algorithms
- **Custom Sample Data**: Support for user-provided test data
- **Multiple Algorithm Types**: Sorting, searching, graph algorithms, dynamic programming

## 📋 Prerequisites

### 1. Python Dependencies
Install the required packages:
```bash
pip install -r requirements.txt
```

### 2. Groq API Key
Get your Groq API key:
1. Visit [Groq Console](https://console.groq.com/)
2. Sign up or log in
3. Create a new API key
4. Copy the API key

### 3. Environment Setup
Set your Groq API key as an environment variable:

**Windows (PowerShell):**
```powershell
$env:GROQ_API_KEY="your-groq-api-key-here"
```

**Windows (Command Prompt):**
```cmd
set GROQ_API_KEY=your-groq-api-key-here
```

**Linux/macOS:**
```bash
export GROQ_API_KEY="your-groq-api-key-here"
```

**Using .env file:**
Create a `.env` file in the project root:
```
GROQ_API_KEY=your-groq-api-key-here
```

## 🏃‍♂️ Quick Start

### 1. Basic Setup
```bash
# Install dependencies
pip install -r requirements.txt

# Set your API key
export GROQ_API_KEY="your-api-key-here"

# Run the enhanced application
python app_with_ai.py
```

### 2. Test AI Integration
```bash
# Test the AI module directly
python ai_integration.py
```

### 3. Access the Application
Open your browser and navigate to:
```
http://localhost:5000
```

## 📁 File Structure

```
CodeGenius/
├── app.py                    # Original Flask application
├── app_with_ai.py           # Enhanced Flask app with AI integration
├── ai_integration.py        # AI integration module
├── requirements.txt         # Python dependencies
├── templates/
│   └── index.html          # Frontend template
├── test_api.py             # API testing script
├── demo.py                 # Feature demonstration
├── README.md               # Main README
├── AI_INTEGRATION_README.md # This file
└── SUMMARY.md              # Implementation summary
```

## 🔧 API Endpoints

### Enhanced Endpoints (with AI)

| Endpoint | Method | Description | AI Features |
|----------|--------|-------------|-------------|
| `/api/generate-code` | POST | Generate code solution | AI-powered generation with fallback |
| `/api/time-complexity` | POST | Get complexity analysis | AI-enhanced analysis |
| `/api/code-visualization` | POST | Get visualization data | AI-generated visualization |
| `/api/ai-status` | GET | Check AI status | AI availability |
| `/api/conversation-history` | GET | Get conversation history | AI memory |
| `/api/clear-conversation` | POST | Clear conversation | AI memory management |

### Request Examples

#### 1. AI-Powered Code Generation
```json
{
  "problem": "Implement an efficient sorting algorithm for large datasets with duplicate handling",
  "algorithmType": "sorting",
  "language": "python",
  "difficulty": "medium",
  "additionalRequirements": "Must be stable and handle edge cases"
}
```

#### 2. Enhanced Complexity Analysis
```json
{
  "algorithm": "QuickSort"
}
```

#### 3. AI-Generated Visualization
```json
{
  "algorithm": "MergeSort",
  "sample_data": [64, 34, 25, 12, 22, 11, 90]
}
```

## 🎯 Usage Examples

### 1. Using the AI Integration Module Directly

```python
from ai_integration import AICodeGenerator, AIConfig

# Initialize AI
config = AIConfig()
ai_generator = AICodeGenerator(config.get_groq_key())

# Generate code
response = ai_generator.generate_code(
    problem_description="Implement binary search with iterative approach",
    algorithm_type="searching",
    programming_language="python",
    difficulty_level="easy"
)

print(f"Algorithm: {response.algorithm_name}")
print(f"Code: {response.code_implementation}")
print(f"Complexity: {response.time_complexity}")
```

### 2. Complexity Analysis

```python
# Analyze complexity
complexity = ai_generator.analyze_complexity("Dijkstra", "graph")
print(f"Best case: {complexity.best_case}")
print(f"Average case: {complexity.average_case}")
print(f"Worst case: {complexity.worst_case}")
```

### 3. Visualization Generation

```python
# Generate visualization
visualization = ai_generator.generate_visualization(
    "BubbleSort",
    "sorting",
    [5, 2, 9, 1, 5, 6]
)

print(f"Steps: {len(visualization.steps)}")
print(f"Initial state: {visualization.initial_state}")
```

## 🔍 AI Configuration

### Model Settings
The AI integration uses the following configuration:

```python
# In ai_integration.py
self.llm = ChatGroq(
    groq_api_key=groq_api_key,
    model_name="llama3-70b-8192",  # Llama3-70B model
    temperature=0.1,               # Low temperature for consistency
    max_tokens=8192               # Maximum response length
)
```

### Customization Options
You can modify the AI behavior by changing:

1. **Model**: Switch to different Groq models
2. **Temperature**: Adjust creativity vs consistency
3. **Max Tokens**: Control response length
4. **Prompts**: Customize system prompts for different use cases

## 🛠️ Troubleshooting

### Common Issues

#### 1. API Key Not Set
```
❌ GROQ_API_KEY not set. Please set the environment variable.
```
**Solution**: Set the environment variable as shown in the setup section.

#### 2. Import Errors
```
ModuleNotFoundError: No module named 'langchain'
```
**Solution**: Install dependencies:
```bash
pip install -r requirements.txt
```

#### 3. AI Generation Fails
```
❌ AI generation failed: [error message]
```
**Solution**: The system will automatically fallback to predefined algorithms.

#### 4. Rate Limiting
```
Rate limit exceeded
```
**Solution**: Wait a moment and try again, or upgrade your Groq plan.

### Debug Mode
Enable debug logging:
```python
import logging
logging.basicConfig(level=logging.DEBUG)
```

## 📊 Performance Comparison

### AI vs Predefined Algorithms

| Feature | AI-Generated | Predefined |
|---------|-------------|------------|
| Code Quality | ⭐⭐⭐⭐⭐ | ⭐⭐⭐⭐ |
| Customization | ⭐⭐⭐⭐⭐ | ⭐⭐ |
| Response Time | ⭐⭐⭐ | ⭐⭐⭐⭐⭐ |
| Reliability | ⭐⭐⭐⭐ | ⭐⭐⭐⭐⭐ |
| Cost | ⭐⭐ | ⭐⭐⭐⭐⭐ |

### When to Use AI vs Fallback

**Use AI when:**
- You need highly customized solutions
- Working with complex or unique problems
- Want detailed explanations and optimization tips
- Need multiple language implementations

**Use Fallback when:**
- Working with standard algorithms
- Need fast response times
- Want guaranteed reliability
- Working offline or without API access

## 🔒 Security Considerations

### API Key Security
- Never commit API keys to version control
- Use environment variables or secure key management
- Rotate keys regularly
- Monitor API usage

### Data Privacy
- The AI integration sends problem descriptions to Groq
- No sensitive data is stored permanently
- Conversation history is stored locally only

## 🚀 Advanced Features

### 1. Conversation Memory
The AI maintains conversation context for better responses:
```python
# Get conversation history
history = ai_generator.get_conversation_history()

# Clear memory
ai_generator.clear_memory()
```

### 2. Custom Prompts
You can customize the AI prompts for specific use cases:
```python
# Modify prompts in ai_integration.py
self.code_generation_system_prompt = "Your custom prompt here..."
```

### 3. Multiple Language Support
The AI can generate code in multiple languages:
- Python
- C++
- Java
- JavaScript

### 4. Algorithm Type Detection
The AI automatically detects algorithm types:
- Sorting algorithms
- Searching algorithms
- Graph algorithms
- Dynamic programming

## 📈 Monitoring and Analytics

### API Status Endpoint
Check AI status:
```bash
curl http://localhost:5000/api/ai-status
```

Response:
```json
{
  "ai_enabled": true,
  "groq_api_key_set": true,
  "status": "active"
}
```

### Usage Tracking
Monitor your Groq API usage:
1. Visit [Groq Console](https://console.groq.com/)
2. Check usage statistics
3. Monitor costs and rate limits

## 🤝 Contributing

### Adding New AI Features
1. Extend the `AICodeGenerator` class
2. Add new prompt templates
3. Update the Flask endpoints
4. Add tests and documentation

### Improving Prompts
1. Modify system prompts in `ai_integration.py`
2. Test with various problem types
3. Optimize for better responses
4. Update documentation

## 📚 Additional Resources

### Documentation
- [LangChain Documentation](https://python.langchain.com/)
- [Groq API Documentation](https://console.groq.com/docs)
- [Flask Documentation](https://flask.palletsprojects.com/)

### Examples
- `demo.py` - Complete feature demonstration
- `test_api.py` - API testing examples
- `ai_integration.py` - Direct AI usage examples

### Support
- Check the troubleshooting section
- Review error logs
- Test with the provided examples
- Contact the development team

## 🎉 Success Stories

### Example AI-Generated Response
```python
# AI-generated QuickSort with optimizations
def optimized_quicksort(arr, low, high):
    """
    Optimized QuickSort implementation with:
    - Median-of-three pivot selection
    - Insertion sort for small subarrays
    - Duplicate handling
    """
    if high - low <= 10:  # Use insertion sort for small arrays
        insertion_sort(arr, low, high)
        return
    
    if low < high:
        pivot = median_of_three(arr, low, high)
        pi = partition_optimized(arr, low, high, pivot)
        optimized_quicksort(arr, low, pi - 1)
        optimized_quicksort(arr, pi + 1, high)
```

This AI integration transforms CodeGenius from a static algorithm repository into a dynamic, intelligent programming assistant that can generate customized solutions for any programming problem! 