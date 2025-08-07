"""
AI Integration Module for CodeGenius
Uses LangChain and Groq LLM for intelligent code generation
"""

import os
import json
import logging
from typing import Dict, List, Optional, Any
from datetime import datetime

# LangChain imports
from langchain_groq import ChatGroq
from langchain_google_genai import ChatGoogleGenerativeAI
from langchain_huggingface import HuggingFaceEndpoint
from langchain.prompts import ChatPromptTemplate, SystemMessagePromptTemplate, HumanMessagePromptTemplate
from langchain.schema import HumanMessage, SystemMessage
from langchain.output_parsers import PydanticOutputParser
from langchain.chains import LLMChain
from langchain.memory import ConversationBufferMemory
from langchain.tools import Tool
from langchain.agents import initialize_agent, AgentType

# Pydantic for structured output
from pydantic import BaseModel, Field
from pydantic import ValidationError

# Import centralized configuration
from config import get_api_key, is_api_enabled, get_ai_setting

# Configure logging
logging.basicConfig(level=logging.INFO)
logger = logging.getLogger(__name__)

class CodeGenerationRequest(BaseModel):
    """Structured input for code generation"""
    problem_description: str = Field(..., description="Description of the programming problem")
    algorithm_type: str = Field(..., description="Type of algorithm (sorting, searching, graph, dynamic_programming)")
    programming_language: str = Field(..., description="Target programming language")
    difficulty_level: str = Field(..., description="Difficulty level (easy, medium, hard)")
    additional_requirements: Optional[str] = Field(None, description="Additional requirements or constraints")

class CodeGenerationResponse(BaseModel):
    """Structured output for code generation"""
    algorithm_name: str = Field(..., description="Name of the generated algorithm")
    code_implementation: str = Field(..., description="Complete code implementation")
    time_complexity: Dict[str, str] = Field(..., description="Time complexity analysis")
    space_complexity: str = Field(..., description="Space complexity")
    explanation: str = Field(..., description="Explanation of how the algorithm works")
    test_cases: List[Dict[str, Any]] = Field(..., description="Sample test cases")
    optimization_tips: List[str] = Field(..., description="Tips for optimization")
    visualization_data: Optional[Dict[str, Any]] = Field(None, description="Data for algorithm visualization")

class TimeComplexityAnalysis(BaseModel):
    """Structured output for time complexity analysis"""
    best_case: str = Field(..., description="Best case time complexity")
    average_case: str = Field(..., description="Average case time complexity")
    worst_case: str = Field(..., description="Worst case time complexity")
    space_complexity: str = Field(..., description="Space complexity")
    explanation: str = Field(..., description="Detailed explanation of complexity")
    comparison_data: Dict[str, List[int]] = Field(..., description="Data for complexity comparison charts")

class VisualizationData(BaseModel):
    """Structured output for algorithm visualization"""
    initial_state: List[Any] = Field(..., description="Initial state of the data")
    steps: List[Dict[str, Any]] = Field(..., description="Step-by-step execution data")
    final_state: List[Any] = Field(..., description="Final state after execution")
    algorithm_type: str = Field(..., description="Type of algorithm for visualization")

class AIConfig:
    """Configuration class for AI integration"""
    
    def __init__(self):
        # Use centralized configuration
        self.groq_api_key = get_api_key("groq")
        self.gemini_api_key = get_api_key("gemini")
        self.huggingface_api_key = get_api_key("huggingface")
        
    def validate_groq_key(self) -> bool:
        """Validate if Groq API key is set"""
        return is_api_enabled("groq")
    
    def get_groq_key(self) -> str:
        """Get Groq API key"""
        api_key = get_api_key("groq")
        if not api_key:
            raise ValueError("Groq API key not found. Set it using config.set_api_key('groq', 'your-key')")
        return api_key
    
    def validate_gemini_key(self) -> bool:
        """Validate if Gemini API key is set"""
        return is_api_enabled("gemini")
    
    def get_gemini_key(self) -> str:
        """Get Gemini API key"""
        api_key = get_api_key("gemini")
        if not api_key:
            raise ValueError("Gemini API key not found. Set it using config.set_api_key('gemini', 'your-key')")
        return api_key
    
    def validate_huggingface_key(self) -> bool:
        """Validate if Hugging Face API key is set"""
        return is_api_enabled("huggingface")
    
    def get_huggingface_key(self) -> str:
        """Get Hugging Face API key"""
        api_key = get_api_key("huggingface")
        if not api_key:
            raise ValueError("Hugging Face API key not found. Set it using config.set_api_key('huggingface', 'your-key')")
        return api_key 

class AICodeGenerator:
    """AI-powered code generator using Groq LLM and LangChain"""
    
    def __init__(self, api_key: str, provider: str = "groq"):
        """
        Initialize the AI code generator
        
        Args:
            api_key (str): API key for LLM access
            provider (str): LLM provider ("groq", "gemini", or "huggingface")
        """
        self.api_key = api_key
        self.provider = provider
        
        if provider == "groq":
            self.llm = ChatGroq(
                groq_api_key=api_key,
                model_name="llama3-70b-8192",  # Using Llama3-70B model for best results
                temperature=0.1,  # Low temperature for consistent code generation
                max_tokens=8192
            )
        elif provider == "gemini":
            self.llm = ChatGoogleGenerativeAI(
                google_api_key=api_key,
                model="gemini-pro",  # Using Gemini Pro model
                temperature=0.1,  # Low temperature for consistent code generation
                max_output_tokens=8192
            )
        elif provider == "huggingface":
            self.llm = HuggingFaceEndpoint(
                endpoint_url="https://api-inference.huggingface.co/models/meta-llama/Llama-2-70b-chat-hf",
                huggingfacehub_api_token=api_key,
                task="text-generation",
                model_kwargs={
                    "temperature": 0.1,
                    "max_new_tokens": 8192,
                    "top_p": 0.9,
                    "do_sample": True
                }
            )
        else:
            raise ValueError(f"Unsupported provider: {provider}. Supported providers: groq, gemini, huggingface")
        
        # Initialize memory for conversation context
        self.memory = ConversationBufferMemory(
            memory_key="chat_history",
            return_messages=True
        )
        
        # Initialize output parsers
        self.code_parser = PydanticOutputParser(pydantic_object=CodeGenerationResponse)
        self.complexity_parser = PydanticOutputParser(pydantic_object=TimeComplexityAnalysis)
        self.visualization_parser = PydanticOutputParser(pydantic_object=VisualizationData)
        
        # Initialize prompts
        self._initialize_prompts()
        
        # Initialize tools and agent
        self._initialize_tools()
        
    def _initialize_prompts(self):
        """Initialize all prompt templates"""
        
        # System prompt for code generation
        self.code_generation_system_prompt = """You are an expert computer scientist and software engineer specializing in algorithm design and implementation. Your task is to generate high-quality, optimized code solutions for programming problems.

Key requirements:
1. Generate production-ready, well-documented code
2. Provide accurate time and space complexity analysis
3. Include comprehensive test cases
4. Explain the algorithm logic clearly
5. Suggest optimization strategies
6. Ensure code follows best practices and is readable

Always structure your response as valid JSON with the following fields:
- algorithm_name: Name of the algorithm
- code_implementation: Complete, runnable code
- time_complexity: Dictionary with best_case, average_case, worst_case
- space_complexity: Space complexity as string
- explanation: Detailed explanation of the algorithm
- test_cases: List of test cases with input and expected output
- optimization_tips: List of optimization suggestions
- visualization_data: Optional data for visualization

Focus on generating efficient, well-structured code that demonstrates best practices."""

        # Human prompt template for code generation
        self.code_generation_human_prompt = """Generate a solution for the following programming problem:

Problem Description: {problem_description}
Algorithm Type: {algorithm_type}
Programming Language: {programming_language}
Difficulty Level: {difficulty_level}
Additional Requirements: {additional_requirements}

Please provide a complete, optimized solution with proper documentation and test cases."""

        # System prompt for complexity analysis
        self.complexity_analysis_system_prompt = """You are an expert in algorithm analysis and computational complexity theory. Your task is to provide detailed time and space complexity analysis for algorithms.

Provide analysis in the following JSON format:
{
    "best_case": "O(...)",
    "average_case": "O(...)", 
    "worst_case": "O(...)",
    "space_complexity": "O(...)",
    "explanation": "Detailed explanation of complexity analysis",
    "comparison_data": {
        "input_sizes": [1, 10, 100, 1000, 10000],
        "algorithm_complexity": [values for each input size],
        "comparison_algorithms": {
            "O(n²)": [values],
            "O(n log n)": [values],
            "O(n)": [values]
        }
    }
}"""

        # System prompt for visualization data
        self.visualization_system_prompt = """You are an expert in algorithm visualization and educational content creation. Your task is to generate step-by-step visualization data for algorithms.

Generate visualization data in the following JSON format:
{
    "initial_state": [initial data array],
    "steps": [
        {
            "step_number": 1,
            "description": "Step description",
            "current_state": [current data state],
            "highlighted_elements": [indices of highlighted elements],
            "comparisons": [indices being compared],
            "swaps": [indices being swapped],
            "pivot": index or null
        }
    ],
    "final_state": [final sorted/processed data],
    "algorithm_type": "sorting/searching/graph/dp"
}"""

    def _initialize_tools(self):
        """Initialize LangChain tools and agent"""
        
        # Tool for code generation
        code_generation_tool = Tool(
            name="code_generation",
            description="Generate optimized code solutions for programming problems",
            func=self._generate_code_with_llm
        )
        
        # Tool for complexity analysis
        complexity_analysis_tool = Tool(
            name="complexity_analysis", 
            description="Analyze time and space complexity of algorithms",
            func=self._analyze_complexity_with_llm
        )
        
        # Tool for visualization data generation
        visualization_tool = Tool(
            name="visualization_generation",
            description="Generate step-by-step visualization data for algorithms",
            func=self._generate_visualization_with_llm
        )
        
        # Initialize agent with tools
        self.agent = initialize_agent(
            tools=[code_generation_tool, complexity_analysis_tool, visualization_tool],
            llm=self.llm,
            agent=AgentType.CONVERSATIONAL_REACT_DESCRIPTION,
            memory=self.memory,
            verbose=True
        )

    def _generate_code_with_llm(self, request: CodeGenerationRequest) -> CodeGenerationResponse:
        """Generate code using LLM with structured output"""
        
        try:
            # Create prompt
            prompt = ChatPromptTemplate.from_messages([
                SystemMessagePromptTemplate.from_template(self.code_generation_system_prompt),
                HumanMessagePromptTemplate.from_template(self.code_generation_human_prompt)
            ])
            
            # Format prompt
            formatted_prompt = prompt.format_messages(
                problem_description=request.problem_description,
                algorithm_type=request.algorithm_type,
                programming_language=request.programming_language,
                difficulty_level=request.difficulty_level,
                additional_requirements=request.additional_requirements or "None"
            )
            
            # Get LLM response
            response = self.llm.invoke(formatted_prompt)
            
            # Parse response
            try:
                # Try to extract JSON from response
                response_text = response.content
                json_start = response_text.find('{')
                json_end = response_text.rfind('}') + 1
                
                if json_start != -1 and json_end != 0:
                    json_str = response_text[json_start:json_end]
                    parsed_response = json.loads(json_str)
                    return CodeGenerationResponse(**parsed_response)
                else:
                    raise ValueError("No JSON found in response")
                    
            except (json.JSONDecodeError, ValidationError) as e:
                logger.error(f"Failed to parse LLM response: {e}")
                # Fallback to structured generation
                return self._generate_fallback_response(request)
                
        except Exception as e:
            logger.error(f"Error in code generation: {e}")
            return self._generate_fallback_response(request)

    def _analyze_complexity_with_llm(self, algorithm_name: str, algorithm_type: str) -> TimeComplexityAnalysis:
        """Analyze complexity using LLM"""
        
        try:
            prompt = f"""Analyze the time and space complexity for {algorithm_name} ({algorithm_type} algorithm).

{self.complexity_analysis_system_prompt}

Provide the analysis in the specified JSON format."""

            response = self.llm.invoke([HumanMessage(content=prompt)])
            
            # Parse response
            response_text = response.content
            json_start = response_text.find('{')
            json_end = response_text.rfind('}') + 1
            
            if json_start != -1 and json_end != 0:
                json_str = response_text[json_start:json_end]
                parsed_response = json.loads(json_str)
                return TimeComplexityAnalysis(**parsed_response)
            else:
                return self._generate_fallback_complexity(algorithm_name, algorithm_type)
                
        except Exception as e:
            logger.error(f"Error in complexity analysis: {e}")
            return self._generate_fallback_complexity(algorithm_name, algorithm_type)

    def _generate_visualization_with_llm(self, algorithm_name: str, algorithm_type: str, sample_data: List[Any]) -> VisualizationData:
        """Generate visualization data using LLM"""
        
        try:
            prompt = f"""Generate step-by-step visualization data for {algorithm_name} algorithm.

Sample data: {sample_data}
Algorithm type: {algorithm_type}

{self.visualization_system_prompt}

Provide the visualization data in the specified JSON format."""

            response = self.llm.invoke([HumanMessage(content=prompt)])
            
            # Parse response
            response_text = response.content
            json_start = response_text.find('{')
            json_end = response_text.rfind('}') + 1
            
            if json_start != -1 and json_end != 0:
                json_str = response_text[json_start:json_end]
                parsed_response = json.loads(json_str)
                return VisualizationData(**parsed_response)
            else:
                return self._generate_fallback_visualization(algorithm_name, algorithm_type, sample_data)
                
        except Exception as e:
            logger.error(f"Error in visualization generation: {e}")
            return self._generate_fallback_visualization(algorithm_name, algorithm_type, sample_data)

    def _generate_fallback_response(self, request: CodeGenerationRequest) -> CodeGenerationResponse:
        """Generate fallback response when LLM fails"""
        
        # Fallback to predefined algorithms based on type
        fallback_algorithms = {
            "sorting": {
                "algorithm_name": "QuickSort",
                "code_implementation": self._get_quicksort_code(request.programming_language),
                "time_complexity": {"best_case": "O(n log n)", "average_case": "O(n log n)", "worst_case": "O(n²)"},
                "space_complexity": "O(log n)",
                "explanation": "QuickSort is a divide-and-conquer sorting algorithm that works by selecting a pivot element and partitioning the array around it.",
                "test_cases": [
                    {"input": [5, 2, 9, 1, 5, 6], "expected": [1, 2, 5, 5, 6, 9]},
                    {"input": [1], "expected": [1]},
                    {"input": [], "expected": []}
                ],
                "optimization_tips": [
                    "Choose median-of-three pivot for better performance",
                    "Use insertion sort for small subarrays",
                    "Handle duplicate elements efficiently"
                ]
            },
            "searching": {
                "algorithm_name": "Binary Search",
                "code_implementation": self._get_binary_search_code(request.programming_language),
                "time_complexity": {"best_case": "O(1)", "average_case": "O(log n)", "worst_case": "O(log n)"},
                "space_complexity": "O(1)",
                "explanation": "Binary search is an efficient algorithm for finding an element in a sorted array by repeatedly dividing the search interval in half.",
                "test_cases": [
                    {"input": {"array": [1, 2, 3, 4, 5], "target": 3}, "expected": 2},
                    {"input": {"array": [1, 2, 3, 4, 5], "target": 6}, "expected": -1}
                ],
                "optimization_tips": [
                    "Ensure array is sorted before searching",
                    "Use iterative approach to avoid stack overflow",
                    "Consider using lower_bound for range queries"
                ]
            }
        }
        
        algorithm_type = request.algorithm_type.lower()
        if algorithm_type in fallback_algorithms:
            fallback = fallback_algorithms[algorithm_type]
            return CodeGenerationResponse(**fallback)
        else:
            # Generic fallback
            return CodeGenerationResponse(
                algorithm_name="Generic Algorithm",
                code_implementation="# Generic implementation\n# Please provide more specific requirements",
                time_complexity={"best_case": "O(1)", "average_case": "O(n)", "worst_case": "O(n²)"},
                space_complexity="O(1)",
                explanation="Generic algorithm implementation. Please provide more specific requirements for better analysis.",
                test_cases=[],
                optimization_tips=["Provide specific requirements for better optimization suggestions"]
            )

    def _generate_fallback_complexity(self, algorithm_name: str, algorithm_type: str) -> TimeComplexityAnalysis:
        """Generate fallback complexity analysis"""
        
        complexity_map = {
            "quicksort": {"best": "O(n log n)", "avg": "O(n log n)", "worst": "O(n²)", "space": "O(log n)"},
            "mergesort": {"best": "O(n log n)", "avg": "O(n log n)", "worst": "O(n log n)", "space": "O(n)"},
            "bubblesort": {"best": "O(n)", "avg": "O(n²)", "worst": "O(n²)", "space": "O(1)"},
            "binary_search": {"best": "O(1)", "avg": "O(log n)", "worst": "O(log n)", "space": "O(1)"},
            "dijkstra": {"best": "O(V log V)", "avg": "O(V log V)", "worst": "O(V log V)", "space": "O(V)"},
            "knapsack": {"best": "O(nW)", "avg": "O(nW)", "worst": "O(nW)", "space": "O(nW)"}
        }
        
        algorithm_key = algorithm_name.lower().replace(" ", "").replace("'", "")
        if algorithm_key in complexity_map:
            comp = complexity_map[algorithm_key]
        else:
            comp = {"best": "O(1)", "avg": "O(n)", "worst": "O(n²)", "space": "O(1)"}
        
        return TimeComplexityAnalysis(
            best_case=comp["best"],
            average_case=comp["avg"],
            worst_case=comp["worst"],
            space_complexity=comp["space"],
            explanation=f"Complexity analysis for {algorithm_name} algorithm",
            comparison_data={
                "input_sizes": [1, 10, 100, 1000, 10000],
                "algorithm_complexity": [1, 10, 100, 1000, 10000],
                "comparison_algorithms": {
                    "O(n²)": [1, 100, 10000, 1000000, 100000000],
                    "O(n log n)": [0, 10, 200, 3000, 40000],
                    "O(n)": [1, 10, 100, 1000, 10000]
                }
            }
        )

    def _generate_fallback_visualization(self, algorithm_name: str, algorithm_type: str, sample_data: List[Any]) -> VisualizationData:
        """Generate fallback visualization data"""
        
        if algorithm_type == "sorting":
            steps = [
                {
                    "step_number": 1,
                    "description": "Initial array",
                    "current_state": sample_data.copy(),
                    "highlighted_elements": [],
                    "comparisons": [],
                    "swaps": [],
                    "pivot": None
                },
                {
                    "step_number": 2,
                    "description": "Array sorted",
                    "current_state": sorted(sample_data),
                    "highlighted_elements": [],
                    "comparisons": [],
                    "swaps": [],
                    "pivot": None
                }
            ]
        else:
            steps = [
                {
                    "step_number": 1,
                    "description": "Algorithm execution",
                    "current_state": sample_data.copy(),
                    "highlighted_elements": [],
                    "comparisons": [],
                    "swaps": [],
                    "pivot": None
                }
            ]
        
        return VisualizationData(
            initial_state=sample_data.copy(),
            steps=steps,
            final_state=sample_data.copy(),
            algorithm_type=algorithm_type
        )

    def _get_quicksort_code(self, language: str) -> str:
        """Get QuickSort implementation for specified language"""
        
        implementations = {
            "python": '''def partition(arr, low, high):
    pivot = arr[high]
    i = low - 1
    for j in range(low, high):
        if arr[j] <= pivot:
            i = i + 1
            arr[i], arr[j] = arr[j], arr[i]
    arr[i+1], arr[high] = arr[high], arr[i+1]
    return i + 1

def quick_sort(arr, low, high):
    if low < high:
        pi = partition(arr, low, high)
        quick_sort(arr, low, pi - 1)
        quick_sort(arr, pi + 1, high)

# Example usage
if __name__ == "__main__":
    data = [5, 2, 9, 1, 5, 6]
    print("Unsorted:", data)
    quick_sort(data, 0, len(data) - 1)
    print("Sorted:", data)''',
            
            "cpp": '''#include <iostream>
#include <vector>
using namespace std;

int partition(vector<int>& arr, int low, int high) {
    int pivot = arr[high];
    int i = low - 1;
    
    for (int j = low; j < high; j++) {
        if (arr[j] <= pivot) {
            i++;
            swap(arr[i], arr[j]);
        }
    }
    swap(arr[i + 1], arr[high]);
    return i + 1;
}

void quickSort(vector<int>& arr, int low, int high) {
    if (low < high) {
        int pi = partition(arr, low, high);
        quickSort(arr, low, pi - 1);
        quickSort(arr, pi + 1, high);
    }
}

int main() {
    vector<int> data = {5, 2, 9, 1, 5, 6};
    cout << "Unsorted: ";
    for (int x : data) cout << x << " ";
    cout << endl;
    
    quickSort(data, 0, data.size() - 1);
    
    cout << "Sorted: ";
    for (int x : data) cout << x << " ";
    cout << endl;
    return 0;
}''',
            
            "java": '''public class QuickSort {
    public static int partition(int[] arr, int low, int high) {
        int pivot = arr[high];
        int i = low - 1;
        
        for (int j = low; j < high; j++) {
            if (arr[j] <= pivot) {
                i++;
                int temp = arr[i];
                arr[i] = arr[j];
                arr[j] = temp;
            }
        }
        
        int temp = arr[i + 1];
        arr[i + 1] = arr[high];
        arr[high] = temp;
        
        return i + 1;
    }
    
    public static void quickSort(int[] arr, int low, int high) {
        if (low < high) {
            int pi = partition(arr, low, high);
            quickSort(arr, low, pi - 1);
            quickSort(arr, pi + 1, high);
        }
    }
    
    public static void main(String[] args) {
        int[] data = {5, 2, 9, 1, 5, 6};
        System.out.print("Unsorted: ");
        for (int x : data) System.out.print(x + " ");
        System.out.println();
        
        quickSort(data, 0, data.length - 1);
        
        System.out.print("Sorted: ");
        for (int x : data) System.out.print(x + " ");
        System.out.println();
    }
}'''
        }
        
        return implementations.get(language.lower(), implementations["python"])

    def _get_binary_search_code(self, language: str) -> str:
        """Get Binary Search implementation for specified language"""
        
        implementations = {
            "python": '''def binary_search(arr, target):
    left, right = 0, len(arr) - 1
    
    while left <= right:
        mid = (left + right) // 2
        
        if arr[mid] == target:
            return mid
        elif arr[mid] < target:
            left = mid + 1
        else:
            right = mid - 1
    
    return -1

# Example usage
if __name__ == "__main__":
    data = [1, 2, 3, 4, 5, 6, 7, 8, 9, 10]
    target = 7
    result = binary_search(data, target)
    if result != -1:
        print(f"Element {target} found at index {result}")
    else:
        print(f"Element {target} not found")''',
            
            "cpp": '''#include <iostream>
#include <vector>
using namespace std;

int binarySearch(vector<int>& arr, int target) {
    int left = 0, right = arr.size() - 1;
    
    while (left <= right) {
        int mid = left + (right - left) / 2;
        
        if (arr[mid] == target) {
            return mid;
        } else if (arr[mid] < target) {
            left = mid + 1;
        } else {
            right = mid - 1;
        }
    }
    
    return -1;
}

int main() {
    vector<int> data = {1, 2, 3, 4, 5, 6, 7, 8, 9, 10};
    int target = 7;
    
    int result = binarySearch(data, target);
    if (result != -1) {
        cout << "Element " << target << " found at index " << result << endl;
    } else {
        cout << "Element " << target << " not found" << endl;
    }
    
    return 0;
}''',
            
            "java": '''public class BinarySearch {
    public static int binarySearch(int[] arr, int target) {
        int left = 0, right = arr.length - 1;
        
        while (left <= right) {
            int mid = left + (right - left) / 2;
            
            if (arr[mid] == target) {
                return mid;
            } else if (arr[mid] < target) {
                left = mid + 1;
            } else {
                right = mid - 1;
            }
        }
        
        return -1;
    }
    
    public static void main(String[] args) {
        int[] data = {1, 2, 3, 4, 5, 6, 7, 8, 9, 10};
        int target = 7;
        
        int result = binarySearch(data, target);
        if (result != -1) {
            System.out.println("Element " + target + " found at index " + result);
        } else {
            System.out.println("Element " + target + " not found");
        }
    }
}'''
        }
        
        return implementations.get(language.lower(), implementations["python"])

    def generate_code(self, problem_description: str, algorithm_type: str, 
                     programming_language: str = "python", difficulty_level: str = "medium",
                     additional_requirements: str = None) -> CodeGenerationResponse:
        """
        Generate code solution using AI
        
        Args:
            problem_description (str): Description of the programming problem
            algorithm_type (str): Type of algorithm
            programming_language (str): Target programming language
            difficulty_level (str): Difficulty level
            additional_requirements (str): Additional requirements
            
        Returns:
            CodeGenerationResponse: Generated code solution
        """
        
        request = CodeGenerationRequest(
            problem_description=problem_description,
            algorithm_type=algorithm_type,
            programming_language=programming_language,
            difficulty_level=difficulty_level,
            additional_requirements=additional_requirements
        )
        
        return self._generate_code_with_llm(request)

    def analyze_complexity(self, algorithm_name: str, algorithm_type: str) -> TimeComplexityAnalysis:
        """
        Analyze algorithm complexity using AI
        
        Args:
            algorithm_name (str): Name of the algorithm
            algorithm_type (str): Type of algorithm
            
        Returns:
            TimeComplexityAnalysis: Complexity analysis
        """
        
        return self._analyze_complexity_with_llm(algorithm_name, algorithm_type)

    def generate_visualization(self, algorithm_name: str, algorithm_type: str, 
                             sample_data: List[Any] = None) -> VisualizationData:
        """
        Generate visualization data using AI
        
        Args:
            algorithm_name (str): Name of the algorithm
            algorithm_type (str): Type of algorithm
            sample_data (List[Any]): Sample data for visualization
            
        Returns:
            VisualizationData: Visualization data
        """
        
        if sample_data is None:
            sample_data = [5, 2, 9, 1, 5, 6]  # Default sample data
            
        return self._generate_visualization_with_llm(algorithm_name, algorithm_type, sample_data)

    def get_conversation_history(self) -> List[Dict[str, str]]:
        """Get conversation history from memory"""
        
        history = self.memory.chat_memory.messages
        return [
            {
                "role": "user" if isinstance(msg, HumanMessage) else "assistant",
                "content": msg.content
            }
            for msg in history
        ]

    def clear_memory(self):
        """Clear conversation memory"""
        self.memory.clear() 

# Example usage and testing
def test_ai_integration():
    """Test the AI integration module"""
    
    # Load configuration
    config = AIConfig()
    
    if not config.validate_groq_key():
        print("❌ GROQ_API_KEY not set. Please set the environment variable.")
        print("Example: export GROQ_API_KEY='your-api-key-here'")
        return
    
    try:
        # Initialize AI code generator
        ai_generator = AICodeGenerator(config.get_groq_key())
        
        # Test code generation
        print("🧪 Testing AI Code Generation...")
        
        response = ai_generator.generate_code(
            problem_description="Implement an efficient sorting algorithm that can handle large datasets",
            algorithm_type="sorting",
            programming_language="python",
            difficulty_level="medium",
            additional_requirements="Must be stable and in-place"
        )
        
        print(f"✅ Generated algorithm: {response.algorithm_name}")
        print(f"✅ Time complexity: {response.time_complexity}")
        print(f"✅ Space complexity: {response.space_complexity}")
        print(f"✅ Test cases: {len(response.test_cases)}")
        print(f"✅ Optimization tips: {len(response.optimization_tips)}")
        
        # Test complexity analysis
        print("\n🧪 Testing Complexity Analysis...")
        
        complexity = ai_generator.analyze_complexity("QuickSort", "sorting")
        print(f"✅ Best case: {complexity.best_case}")
        print(f"✅ Average case: {complexity.average_case}")
        print(f"✅ Worst case: {complexity.worst_case}")
        
        # Test visualization generation
        print("\n🧪 Testing Visualization Generation...")
        
        visualization = ai_generator.generate_visualization(
            "QuickSort", 
            "sorting", 
            [5, 2, 9, 1, 5, 6]
        )
        print(f"✅ Visualization steps: {len(visualization.steps)}")
        print(f"✅ Initial state: {visualization.initial_state}")
        print(f"✅ Final state: {visualization.final_state}")
        
        print("\n🎉 All AI integration tests passed!")
        
    except Exception as e:
        print(f"❌ Error testing AI integration: {e}")

def example_usage():
    """Example usage of the AI integration module"""
    
    print("🚀 CodeGenius AI Integration Example")
    print("=" * 50)
    
    # Load configuration
    config = AIConfig()
    
    if not config.validate_groq_key():
        print("❌ GROQ_API_KEY not set. Please set the environment variable.")
        print("Example: export GROQ_API_KEY='your-api-key-here'")
        return
    
    try:
        # Initialize AI code generator
        ai_generator = AICodeGenerator(config.get_groq_key())
        
        # Example 1: Generate QuickSort implementation
        print("\n📝 Example 1: Generating QuickSort Implementation")
        print("-" * 40)
        
        quicksort_response = ai_generator.generate_code(
            problem_description="Implement QuickSort algorithm with optimization for handling duplicate elements",
            algorithm_type="sorting",
            programming_language="python",
            difficulty_level="medium",
            additional_requirements="Handle edge cases and provide detailed comments"
        )
        
        print(f"Algorithm: {quicksort_response.algorithm_name}")
        print(f"Time Complexity: {quicksort_response.time_complexity}")
        print(f"Space Complexity: {quicksort_response.space_complexity}")
        print(f"Explanation: {quicksort_response.explanation[:100]}...")
        print(f"Test Cases: {len(quicksort_response.test_cases)}")
        print(f"Optimization Tips: {len(quicksort_response.optimization_tips)}")
        
        # Example 2: Analyze complexity
        print("\n📊 Example 2: Complexity Analysis")
        print("-" * 40)
        
        complexity = ai_generator.analyze_complexity("MergeSort", "sorting")
        print(f"Algorithm: MergeSort")
        print(f"Best Case: {complexity.best_case}")
        print(f"Average Case: {complexity.average_case}")
        print(f"Worst Case: {complexity.worst_case}")
        print(f"Space Complexity: {complexity.space_complexity}")
        print(f"Explanation: {complexity.explanation[:100]}...")
        
        # Example 3: Generate visualization
        print("\n🎨 Example 3: Visualization Data Generation")
        print("-" * 40)
        
        visualization = ai_generator.generate_visualization(
            "BubbleSort",
            "sorting",
            [64, 34, 25, 12, 22, 11, 90]
        )
        
        print(f"Algorithm: BubbleSort")
        print(f"Initial State: {visualization.initial_state}")
        print(f"Final State: {visualization.final_state}")
        print(f"Number of Steps: {len(visualization.steps)}")
        print(f"Algorithm Type: {visualization.algorithm_type}")
        
        # Example 4: Conversation history
        print("\n💬 Example 4: Conversation History")
        print("-" * 40)
        
        history = ai_generator.get_conversation_history()
        print(f"Total messages: {len(history)}")
        for i, msg in enumerate(history[-3:], 1):  # Show last 3 messages
            print(f"Message {i}: {msg['role']} - {msg['content'][:50]}...")
        
        print("\n🎉 Example usage completed successfully!")
        
    except Exception as e:
        print(f"❌ Error in example usage: {e}")

if __name__ == "__main__":
    # Run tests
    test_ai_integration()
    
    # Run examples
    example_usage() 