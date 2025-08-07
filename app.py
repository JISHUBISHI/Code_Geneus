from flask import Flask, render_template, request, jsonify
import json
import re
from datetime import datetime
import random

app = Flask(__name__)

# Sample algorithms database
ALGORITHMS = {
    "sorting": {
        "quicksort": {
            "name": "QuickSort",
            "description": "A highly efficient, comparison-based sorting algorithm that uses a divide-and-conquer strategy.",
            "code": """def partition(arr, low, high):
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
    print("Sorted:", data)""",
            "complexity": {
                "best_time": "O(n log n)",
                "average_time": "O(n log n)",
                "worst_time": "O(n²)",
                "space": "O(log n)"
            },
            "visualization_data": {
                "initial_array": [5, 2, 9, 1, 5, 6],
                "steps": [
                    {"description": "Initial array", "array": [5, 2, 9, 1, 5, 6], "pivot": None, "comparisons": []},
                    {"description": "Select pivot = 6", "array": [5, 2, 9, 1, 5, 6], "pivot": 5, "comparisons": []},
                    {"description": "Compare 5 with pivot 6", "array": [5, 2, 9, 1, 5, 6], "pivot": 5, "comparisons": [0, 5]},
                    {"description": "5 <= 6, swap with itself", "array": [5, 2, 9, 1, 5, 6], "pivot": 5, "comparisons": [0, 5]},
                    {"description": "Compare 2 with pivot 6", "array": [5, 2, 9, 1, 5, 6], "pivot": 5, "comparisons": [1, 5]},
                    {"description": "2 <= 6, swap 2 and 5", "array": [2, 5, 9, 1, 5, 6], "pivot": 5, "comparisons": [1, 5]},
                    {"description": "Compare 9 with pivot 6", "array": [2, 5, 9, 1, 5, 6], "pivot": 5, "comparisons": [2, 5]},
                    {"description": "9 > 6, no swap", "array": [2, 5, 9, 1, 5, 6], "pivot": 5, "comparisons": [2, 5]},
                    {"description": "Compare 1 with pivot 6", "array": [2, 5, 9, 1, 5, 6], "pivot": 5, "comparisons": [3, 5]},
                    {"description": "1 <= 6, swap 1 and 9", "array": [2, 1, 5, 9, 5, 6], "pivot": 5, "comparisons": [3, 5]},
                    {"description": "Compare 5 with pivot 6", "array": [2, 1, 5, 9, 5, 6], "pivot": 5, "comparisons": [4, 5]},
                    {"description": "5 <= 6, swap 5 and 9", "array": [2, 1, 5, 5, 9, 6], "pivot": 5, "comparisons": [4, 5]},
                    {"description": "Place pivot in final position", "array": [2, 1, 5, 5, 6, 9], "pivot": 4, "comparisons": []},
                    {"description": "Recursively sort left partition", "array": [1, 2, 5, 5, 6, 9], "pivot": None, "comparisons": []},
                    {"description": "Recursively sort right partition", "array": [1, 2, 5, 5, 6, 9], "pivot": None, "comparisons": []},
                    {"description": "Array is now sorted!", "array": [1, 2, 5, 5, 6, 9], "pivot": None, "comparisons": []}
                ]
            }
        },
        "mergesort": {
            "name": "MergeSort",
            "description": "A stable, divide-and-conquer sorting algorithm that produces a sorted array.",
            "code": """def merge(arr, left, mid, right):
    left_arr = arr[left:mid+1]
    right_arr = arr[mid+1:right+1]
    
    i = j = 0
    k = left
    
    while i < len(left_arr) and j < len(right_arr):
        if left_arr[i] <= right_arr[j]:
            arr[k] = left_arr[i]
            i += 1
        else:
            arr[k] = right_arr[j]
            j += 1
        k += 1
    
    while i < len(left_arr):
        arr[k] = left_arr[i]
        i += 1
        k += 1
    
    while j < len(right_arr):
        arr[k] = right_arr[j]
        j += 1
        k += 1

def merge_sort(arr, left, right):
    if left < right:
        mid = (left + right) // 2
        merge_sort(arr, left, mid)
        merge_sort(arr, mid + 1, right)
        merge(arr, left, mid, right)

# Example usage
if __name__ == "__main__":
    data = [5, 2, 9, 1, 5, 6]
    print("Unsorted:", data)
    merge_sort(data, 0, len(data) - 1)
    print("Sorted:", data)""",
            "complexity": {
                "best_time": "O(n log n)",
                "average_time": "O(n log n)",
                "worst_time": "O(n log n)",
                "space": "O(n)"
            }
        },
        "bubblesort": {
            "name": "BubbleSort",
            "description": "A simple sorting algorithm that repeatedly steps through the list, compares adjacent elements and swaps them if they are in the wrong order.",
            "code": """def bubble_sort(arr):
    n = len(arr)
    for i in range(n):
        swapped = False
        for j in range(0, n - i - 1):
            if arr[j] > arr[j + 1]:
                arr[j], arr[j + 1] = arr[j + 1], arr[j]
                swapped = True
        if not swapped:
            break

# Example usage
if __name__ == "__main__":
    data = [5, 2, 9, 1, 5, 6]
    print("Unsorted:", data)
    bubble_sort(data)
    print("Sorted:", data)""",
            "complexity": {
                "best_time": "O(n)",
                "average_time": "O(n²)",
                "worst_time": "O(n²)",
                "space": "O(1)"
            }
        }
    },
    "searching": {
        "binary_search": {
            "name": "Binary Search",
            "description": "An efficient algorithm for finding an element in a sorted array by repeatedly dividing the search interval in half.",
            "code": """def binary_search(arr, target):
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
        print(f"Element {target} not found")""",
            "complexity": {
                "best_time": "O(1)",
                "average_time": "O(log n)",
                "worst_time": "O(log n)",
                "space": "O(1)"
            }
        }
    },
    "graph": {
        "dijkstra": {
            "name": "Dijkstra's Algorithm",
            "description": "An algorithm for finding the shortest paths between nodes in a graph with non-negative edge weights.",
            "code": """import heapq

def dijkstra(graph, start):
    distances = {node: float('infinity') for node in graph}
    distances[start] = 0
    pq = [(0, start)]
    
    while pq:
        current_distance, current_node = heapq.heappop(pq)
        
        if current_distance > distances[current_node]:
            continue
            
        for neighbor, weight in graph[current_node].items():
            distance = current_distance + weight
            
            if distance < distances[neighbor]:
                distances[neighbor] = distance
                heapq.heappush(pq, (distance, neighbor))
    
    return distances

# Example usage
if __name__ == "__main__":
    graph = {
        'A': {'B': 1, 'C': 4},
        'B': {'A': 1, 'C': 2, 'D': 5},
        'C': {'A': 4, 'B': 2, 'D': 1},
        'D': {'B': 5, 'C': 1}
    }
    
    start_node = 'A'
    distances = dijkstra(graph, start_node)
    print(f"Shortest distances from {start_node}:", distances)""",
            "complexity": {
                "best_time": "O(V log V)",
                "average_time": "O(V log V)",
                "worst_time": "O(V log V)",
                "space": "O(V)"
            }
        }
    },
    "dynamic_programming": {
        "knapsack": {
            "name": "0/1 Knapsack Problem",
            "description": "A classic optimization problem where items must be either taken entirely or left behind.",
            "code": """def knapsack(values, weights, capacity):
    n = len(values)
    dp = [[0 for _ in range(capacity + 1)] for _ in range(n + 1)]
    
    for i in range(1, n + 1):
        for w in range(capacity + 1):
            if weights[i-1] <= w:
                dp[i][w] = max(dp[i-1][w], dp[i-1][w-weights[i-1]] + values[i-1])
            else:
                dp[i][w] = dp[i-1][w]
    
    return dp[n][capacity]

# Example usage
if __name__ == "__main__":
    values = [60, 100, 120]
    weights = [10, 20, 30]
    capacity = 50
    
    max_value = knapsack(values, weights, capacity)
    print(f"Maximum value that can be obtained: {max_value}")""",
            "complexity": {
                "best_time": "O(nW)",
                "average_time": "O(nW)",
                "worst_time": "O(nW)",
                "space": "O(nW)"
            }
        }
    }
}

@app.route('/')
def index():
    return render_template('index.html')

@app.route('/api/generate-code', methods=['POST'])
def generate_code():
    try:
        data = request.get_json()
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
        
        # Get algorithm data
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
            'generated_at': datetime.now().isoformat()
        }
        
        # Add visualization data if available
        if 'visualization_data' in algorithm_data:
            response['visualization_data'] = algorithm_data['visualization_data']
        
        return jsonify(response)
        
    except Exception as e:
        return jsonify({'error': str(e)}), 500

@app.route('/api/time-complexity', methods=['POST'])
def get_time_complexity():
    try:
        data = request.get_json()
        algorithm_name = data.get('algorithm', '').lower()
        
        # Find algorithm complexity data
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
            'algorithm_name': algorithm_name
        }
        
        return jsonify(response)
        
    except Exception as e:
        return jsonify({'error': str(e)}), 500

@app.route('/api/code-visualization', methods=['POST'])
def get_code_visualization():
    try:
        data = request.get_json()
        algorithm_name = data.get('algorithm', '').lower()
        
        # Find algorithm visualization data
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
            'algorithm_name': algorithm_name
        }
        
        return jsonify(response)
        
    except Exception as e:
        return jsonify({'error': str(e)}), 500

@app.route('/api/sample-problems')
def get_sample_problems():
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

if __name__ == '__main__':
    app.run(debug=True, host='0.0.0.0', port=5000) 