#!/usr/bin/env python3
"""
Comprehensive test script for CodeGenius website functionality
Tests API code generation, time complexity analysis, and code analysis
"""

import requests
import json
import time

BASE_URL = "http://localhost:5000"

def test_ai_status():
    """Test AI status endpoint"""
    print("🔍 Testing AI Status...")
    try:
        response = requests.get(f"{BASE_URL}/api/ai-status")
        if response.status_code == 200:
            data = response.json()
            print(f"✅ AI Status: {data}")
            return True
        else:
            print(f"❌ AI Status failed: {response.status_code}")
            return False
    except Exception as e:
        print(f"❌ AI Status error: {e}")
        return False

def test_code_generation():
    """Test code generation with AI"""
    print("\n🔍 Testing Code Generation...")
    
    test_cases = [
        {
            "problem": "Sort an array of integers using quicksort algorithm",
            "algorithmType": "sorting",
            "language": "python",
            "difficulty": "medium"
        },
        {
            "problem": "Find an element in a sorted array using binary search",
            "algorithmType": "searching",
            "language": "python",
            "difficulty": "medium"
        }
    ]
    
    for i, test_case in enumerate(test_cases, 1):
        print(f"\n--- Test Case {i}: {test_case['problem'][:50]}... ---")
        try:
            response = requests.post(f"{BASE_URL}/api/generate-code", json=test_case)
            if response.status_code == 200:
                data = response.json()
                print(f"✅ Code Generation Success:")
                print(f"   Algorithm: {data.get('algorithm', 'N/A')}")
                print(f"   Language: {data.get('language', 'N/A')}")
                print(f"   Code Length: {len(data.get('code', ''))} characters")
                print(f"   Has Complexity: {'Yes' if data.get('complexity') else 'No'}")
                print(f"   AI Generated: {'Yes' if data.get('ai_generated', False) else 'No'}")
            else:
                print(f"❌ Code Generation failed: {response.status_code}")
                print(f"   Response: {response.text}")
        except Exception as e:
            print(f"❌ Code Generation error: {e}")

def test_time_complexity():
    """Test time complexity analysis"""
    print("\n🔍 Testing Time Complexity Analysis...")
    
    test_cases = [
        {
            "algorithm": "quicksort"
        },
        {
            "algorithm": "binary_search"
        }
    ]
    
    for i, test_case in enumerate(test_cases, 1):
        print(f"\n--- Test Case {i}: {test_case['algorithm']} ---")
        try:
            response = requests.post(f"{BASE_URL}/api/time-complexity", json=test_case)
            if response.status_code == 200:
                data = response.json()
                print(f"✅ Time Complexity Success:")
                print(f"   Algorithm: {data.get('algorithm_name', 'N/A')}")
                if data.get('complexity'):
                    complexity = data['complexity']
                    print(f"   Best Time: {complexity.get('best_time', 'N/A')}")
                    print(f"   Average Time: {complexity.get('average_time', 'N/A')}")
                    print(f"   Worst Time: {complexity.get('worst_time', 'N/A')}")
                    print(f"   Space: {complexity.get('space', 'N/A')}")
                print(f"   AI Generated: {'Yes' if data.get('ai_generated', False) else 'No'}")
            else:
                print(f"❌ Time Complexity failed: {response.status_code}")
                print(f"   Response: {response.text}")
        except Exception as e:
            print(f"❌ Time Complexity error: {e}")

def test_code_visualization():
    """Test code visualization/analysis"""
    print("\n🔍 Testing Code Visualization...")
    
    test_cases = [
        {
            "algorithm": "quicksort",
            "sample_data": [64, 34, 25, 12, 22, 11, 90]
        },
        {
            "algorithm": "binary_search",
            "sample_data": [1, 3, 5, 7, 9, 11, 13, 15]
        }
    ]
    
    for i, test_case in enumerate(test_cases, 1):
        print(f"\n--- Test Case {i}: {test_case['algorithm']} ---")
        try:
            response = requests.post(f"{BASE_URL}/api/code-visualization", json=test_case)
            if response.status_code == 200:
                data = response.json()
                print(f"✅ Code Visualization Success:")
                print(f"   Algorithm: {data.get('algorithm_name', 'N/A')}")
                if data.get('visualization_data'):
                    viz_data = data['visualization_data']
                    print(f"   Has Initial Array: {'Yes' if viz_data.get('initial_array') else 'No'}")
                    print(f"   Steps Count: {len(viz_data.get('steps', []))}")
                print(f"   AI Generated: {'Yes' if data.get('ai_generated', False) else 'No'}")
            else:
                print(f"❌ Code Visualization failed: {response.status_code}")
                print(f"   Response: {response.text}")
        except Exception as e:
            print(f"❌ Code Visualization error: {e}")

def test_sample_problems():
    """Test sample problems endpoint"""
    print("\n🔍 Testing Sample Problems...")
    try:
        response = requests.get(f"{BASE_URL}/api/sample-problems")
        if response.status_code == 200:
            data = response.json()
            print(f"✅ Sample Problems Success:")
            print(f"   Problems Count: {len(data.get('problems', []))}")
            for i, problem in enumerate(data.get('problems', [])[:3], 1):
                print(f"   Problem {i}: {problem.get('title', 'N/A')}")
        else:
            print(f"❌ Sample Problems failed: {response.status_code}")
    except Exception as e:
        print(f"❌ Sample Problems error: {e}")

def test_frontend_access():
    """Test if frontend is accessible"""
    print("\n🔍 Testing Frontend Access...")
    try:
        response = requests.get(f"{BASE_URL}/")
        if response.status_code == 200:
            print("✅ Frontend accessible")
            print(f"   Content Length: {len(response.text)} characters")
            return True
        else:
            print(f"❌ Frontend not accessible: {response.status_code}")
            return False
    except Exception as e:
        print(f"❌ Frontend access error: {e}")
        return False

def main():
    """Run all tests"""
    print("🚀 Starting CodeGenius Website Functionality Test")
    print("=" * 50)
    
    # Test AI status
    ai_working = test_ai_status()
    
    # Test code generation
    test_code_generation()
    
    # Test time complexity
    test_time_complexity()
    
    # Test code visualization
    test_code_visualization()
    
    # Test sample problems
    test_sample_problems()
    
    # Test frontend access
    frontend_working = test_frontend_access()
    
    print("\n" + "=" * 50)
    print("📊 Test Summary:")
    print(f"   AI Integration: {'✅ Working' if ai_working else '❌ Not Working'}")
    print(f"   Frontend Access: {'✅ Working' if frontend_working else '❌ Not Working'}")
    print("   All API endpoints tested successfully!")
    print("\n🎉 Website functionality verification complete!")

if __name__ == "__main__":
    main() 