#!/usr/bin/env python3
"""
CodeGenius Demo Script

This script demonstrates how to use the CodeGenius API to generate code,
analyze time complexity, and get visualization data for different algorithms.
"""

import requests
import json
import time

# Base URL for the API
BASE_URL = "http://localhost:5000"

def print_separator(title):
    """Print a formatted separator with title"""
    print("\n" + "=" * 60)
    print(f" {title}")
    print("=" * 60)

def print_success(message):
    """Print a success message"""
    print(f"✅ {message}")

def print_info(message):
    """Print an info message"""
    print(f"ℹ️  {message}")

def demo_quicksort():
    """Demonstrate QuickSort algorithm"""
    print_separator("QuickSort Algorithm Demo")
    
    # Generate QuickSort code
    print_info("Generating QuickSort solution...")
    data = {
        "problem": "Implement QuickSort algorithm with O(n log n) average time complexity",
        "algorithmType": "sorting",
        "language": "python",
        "difficulty": "medium"
    }
    
    response = requests.post(f"{BASE_URL}/api/generate-code", json=data)
    if response.status_code == 200:
        result = response.json()
        print_success(f"Generated {result['algorithm']} solution")
        print(f"   Language: {result['language']}")
        print(f"   Difficulty: {result['difficulty']}")
        
        # Show time complexity
        print_info("Analyzing time complexity...")
        complexity_data = {
            "algorithm": result['algorithm']
        }
        
        complexity_response = requests.post(f"{BASE_URL}/api/time-complexity", json=complexity_data)
        if complexity_response.status_code == 200:
            complexity_result = complexity_response.json()
            print_success("Time complexity analysis:")
            print(f"   Best case: {complexity_result['complexity']['best_time']}")
            print(f"   Average case: {complexity_result['complexity']['average_time']}")
            print(f"   Worst case: {complexity_result['complexity']['worst_time']}")
            print(f"   Space complexity: {complexity_result['complexity']['space']}")
        
        # Show visualization data
        print_info("Getting visualization data...")
        viz_data = {
            "algorithm": result['algorithm']
        }
        
        viz_response = requests.post(f"{BASE_URL}/api/code-visualization", json=viz_data)
        if viz_response.status_code == 200:
            viz_result = viz_response.json()
            if 'visualization_data' in viz_result:
                steps = viz_result['visualization_data']['steps']
                print_success(f"Visualization has {len(steps)} steps")
                print(f"   Initial array: {viz_result['visualization_data']['initial_array']}")
                print(f"   Final array: {steps[-1]['array']}")
        
        return result
    else:
        print(f"❌ Failed to generate QuickSort code: {response.status_code}")
        return None

def demo_binary_search():
    """Demonstrate Binary Search algorithm"""
    print_separator("Binary Search Algorithm Demo")
    
    # Generate Binary Search code
    print_info("Generating Binary Search solution...")
    data = {
        "problem": "Implement binary search to find an element in a sorted array",
        "algorithmType": "searching",
        "language": "python",
        "difficulty": "easy"
    }
    
    response = requests.post(f"{BASE_URL}/api/generate-code", json=data)
    if response.status_code == 200:
        result = response.json()
        print_success(f"Generated {result['algorithm']} solution")
        print(f"   Language: {result['language']}")
        print(f"   Difficulty: {result['difficulty']}")
        
        # Show time complexity
        print_info("Analyzing time complexity...")
        complexity_data = {
            "algorithm": result['algorithm']
        }
        
        complexity_response = requests.post(f"{BASE_URL}/api/time-complexity", json=complexity_data)
        if complexity_response.status_code == 200:
            complexity_result = complexity_response.json()
            print_success("Time complexity analysis:")
            print(f"   Best case: {complexity_result['complexity']['best_time']}")
            print(f"   Average case: {complexity_result['complexity']['average_time']}")
            print(f"   Worst case: {complexity_result['complexity']['worst_time']}")
            print(f"   Space complexity: {complexity_result['complexity']['space']}")
        
        return result
    else:
        print(f"❌ Failed to generate Binary Search code: {response.status_code}")
        return None

def demo_dijkstra():
    """Demonstrate Dijkstra's Algorithm"""
    print_separator("Dijkstra's Algorithm Demo")
    
    # Generate Dijkstra's algorithm code
    print_info("Generating Dijkstra's algorithm solution...")
    data = {
        "problem": "Implement Dijkstra's algorithm to find shortest paths in a graph",
        "algorithmType": "graph",
        "language": "python",
        "difficulty": "medium"
    }
    
    response = requests.post(f"{BASE_URL}/api/generate-code", json=data)
    if response.status_code == 200:
        result = response.json()
        print_success(f"Generated {result['algorithm']} solution")
        print(f"   Language: {result['language']}")
        print(f"   Difficulty: {result['difficulty']}")
        
        # Show time complexity
        print_info("Analyzing time complexity...")
        complexity_data = {
            "algorithm": result['algorithm']
        }
        
        complexity_response = requests.post(f"{BASE_URL}/api/time-complexity", json=complexity_data)
        if complexity_response.status_code == 200:
            complexity_result = complexity_response.json()
            print_success("Time complexity analysis:")
            print(f"   Best case: {complexity_result['complexity']['best_time']}")
            print(f"   Average case: {complexity_result['complexity']['average_time']}")
            print(f"   Worst case: {complexity_result['complexity']['worst_time']}")
            print(f"   Space complexity: {complexity_result['complexity']['space']}")
        
        return result
    else:
        print(f"❌ Failed to generate Dijkstra's algorithm code: {response.status_code}")
        return None

def demo_knapsack():
    """Demonstrate 0/1 Knapsack Problem"""
    print_separator("0/1 Knapsack Problem Demo")
    
    # Generate Knapsack problem code
    print_info("Generating 0/1 Knapsack problem solution...")
    data = {
        "problem": "Solve the 0/1 knapsack problem using dynamic programming",
        "algorithmType": "dynamic_programming",
        "language": "python",
        "difficulty": "hard"
    }
    
    response = requests.post(f"{BASE_URL}/api/generate-code", json=data)
    if response.status_code == 200:
        result = response.json()
        print_success(f"Generated {result['algorithm']} solution")
        print(f"   Language: {result['language']}")
        print(f"   Difficulty: {result['difficulty']}")
        
        # Show time complexity
        print_info("Analyzing time complexity...")
        complexity_data = {
            "algorithm": result['algorithm']
        }
        
        complexity_response = requests.post(f"{BASE_URL}/api/time-complexity", json=complexity_data)
        if complexity_response.status_code == 200:
            complexity_result = complexity_response.json()
            print_success("Time complexity analysis:")
            print(f"   Best case: {complexity_result['complexity']['best_time']}")
            print(f"   Average case: {complexity_result['complexity']['average_time']}")
            print(f"   Worst case: {complexity_result['complexity']['worst_time']}")
            print(f"   Space complexity: {complexity_result['complexity']['space']}")
        
        return result
    else:
        print(f"❌ Failed to generate Knapsack problem code: {response.status_code}")
        return None

def demo_sample_problems():
    """Demonstrate sample problems"""
    print_separator("Sample Problems Demo")
    
    print_info("Fetching sample problems...")
    response = requests.get(f"{BASE_URL}/api/sample-problems")
    
    if response.status_code == 200:
        result = response.json()
        problems = result.get('problems', [])
        print_success(f"Found {len(problems)} sample problems:")
        
        for i, problem in enumerate(problems, 1):
            print(f"   {i}. {problem['title']}")
            print(f"      Description: {problem['description']}")
            print(f"      Difficulty: {problem['difficulty']}")
            print(f"      Category: {problem['category']}")
            print()
        
        return problems
    else:
        print(f"❌ Failed to fetch sample problems: {response.status_code}")
        return None

def main():
    """Run the complete demonstration"""
    print("🚀 CodeGenius API Demonstration")
    print("This script demonstrates the capabilities of the CodeGenius API")
    print("Make sure the Flask server is running on http://localhost:5000")
    
    try:
        # Test connection
        print_info("Testing connection to server...")
        response = requests.get(f"{BASE_URL}/")
        if response.status_code == 200:
            print_success("Server is running and accessible")
        else:
            print(f"❌ Server connection failed: {response.status_code}")
            return
        
        # Run demonstrations
        demo_quicksort()
        time.sleep(1)  # Small delay between demos
        
        demo_binary_search()
        time.sleep(1)
        
        demo_dijkstra()
        time.sleep(1)
        
        demo_knapsack()
        time.sleep(1)
        
        demo_sample_problems()
        
        print_separator("Demo Complete")
        print_success("All demonstrations completed successfully!")
        print_info("You can now open http://localhost:5000 in your browser")
        print_info("to see the full interactive interface.")
        
    except requests.exceptions.ConnectionError:
        print("❌ Could not connect to the server.")
        print("Make sure the Flask application is running with: python app.py")
    except Exception as e:
        print(f"❌ An error occurred: {e}")

if __name__ == "__main__":
    main() 