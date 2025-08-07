import requests
import json

# Base URL for the API
BASE_URL = "http://localhost:5000"

def test_generate_code():
    """Test the code generation endpoint"""
    print("Testing code generation...")
    
    data = {
        "problem": "Implement QuickSort algorithm",
        "algorithmType": "sorting",
        "language": "python",
        "difficulty": "medium"
    }
    
    try:
        response = requests.post(f"{BASE_URL}/api/generate-code", json=data)
        if response.status_code == 200:
            result = response.json()
            print("✅ Code generation successful!")
            print(f"Algorithm: {result.get('algorithm')}")
            print(f"Language: {result.get('language')}")
            print(f"Has visualization data: {'visualization_data' in result}")
            return result
        else:
            print(f"❌ Code generation failed: {response.status_code}")
            print(response.text)
            return None
    except Exception as e:
        print(f"❌ Error testing code generation: {e}")
        return None

def test_time_complexity(algorithm_name):
    """Test the time complexity endpoint"""
    print(f"\nTesting time complexity for {algorithm_name}...")
    
    data = {
        "algorithm": algorithm_name
    }
    
    try:
        response = requests.post(f"{BASE_URL}/api/time-complexity", json=data)
        if response.status_code == 200:
            result = response.json()
            print("✅ Time complexity analysis successful!")
            print(f"Best time: {result.get('complexity', {}).get('best_time')}")
            print(f"Average time: {result.get('complexity', {}).get('average_time')}")
            print(f"Worst time: {result.get('complexity', {}).get('worst_time')}")
            return result
        else:
            print(f"❌ Time complexity analysis failed: {response.status_code}")
            print(response.text)
            return None
    except Exception as e:
        print(f"❌ Error testing time complexity: {e}")
        return None

def test_code_visualization(algorithm_name):
    """Test the code visualization endpoint"""
    print(f"\nTesting code visualization for {algorithm_name}...")
    
    data = {
        "algorithm": algorithm_name
    }
    
    try:
        response = requests.post(f"{BASE_URL}/api/code-visualization", json=data)
        if response.status_code == 200:
            result = response.json()
            print("✅ Code visualization successful!")
            print(f"Has visualization data: {'visualization_data' in result}")
            if 'visualization_data' in result:
                steps = result['visualization_data'].get('steps', [])
                print(f"Number of visualization steps: {len(steps)}")
            return result
        else:
            print(f"❌ Code visualization failed: {response.status_code}")
            print(response.text)
            return None
    except Exception as e:
        print(f"❌ Error testing code visualization: {e}")
        return None

def test_sample_problems():
    """Test the sample problems endpoint"""
    print("\nTesting sample problems...")
    
    try:
        response = requests.get(f"{BASE_URL}/api/sample-problems")
        if response.status_code == 200:
            result = response.json()
            print("✅ Sample problems successful!")
            problems = result.get('problems', [])
            print(f"Number of sample problems: {len(problems)}")
            for problem in problems:
                print(f"  - {problem.get('title')} ({problem.get('difficulty')})")
            return result
        else:
            print(f"❌ Sample problems failed: {response.status_code}")
            print(response.text)
            return None
    except Exception as e:
        print(f"❌ Error testing sample problems: {e}")
        return None

def main():
    """Run all tests"""
    print("🧪 Testing CodeGenius API Endpoints")
    print("=" * 50)
    
    # Test code generation
    code_result = test_generate_code()
    
    if code_result:
        algorithm_name = code_result.get('algorithm', 'QuickSort')
        
        # Test time complexity
        test_time_complexity(algorithm_name)
        
        # Test code visualization
        test_code_visualization(algorithm_name)
    
    # Test sample problems
    test_sample_problems()
    
    print("\n" + "=" * 50)
    print("🎉 API testing completed!")

if __name__ == "__main__":
    main() 