# CodeGenius - AI Programming Assistant

A Flask-based web application that generates optimized programming solutions with detailed complexity analysis and interactive visualizations.

## Features

- **AI-Powered Code Generation**: Generate optimized solutions for various algorithms
- **Time Complexity Analysis**: Interactive charts showing algorithm performance
- **Code Visualization**: Step-by-step animated explanations of how algorithms work
- **Multiple Algorithm Support**: Sorting, searching, graph algorithms, and dynamic programming
- **Modern UI**: Beautiful, responsive interface with dark theme

## Supported Algorithms

### Sorting Algorithms
- QuickSort
- MergeSort
- BubbleSort

### Searching Algorithms
- Binary Search

### Graph Algorithms
- Dijkstra's Algorithm

### Dynamic Programming
- 0/1 Knapsack Problem

## Installation

1. **Clone the repository** (if applicable) or navigate to the project directory

2. **Install Python dependencies**:
   ```bash
   pip install -r requirements.txt
   ```

3. **Run the application**:
   ```bash
   python app.py
   ```

4. **Open your browser** and navigate to:
   ```
   http://localhost:5000
   ```

## Usage

1. **Enter a Problem**: Describe the programming problem you want to solve
2. **Select Options**: Choose algorithm type, programming language, and difficulty
3. **Generate Solution**: Click "Generate AI-Powered Solution" to get the code
4. **Analyze Complexity**: Click "Time Complexity" to see performance analysis
5. **Visualize Code**: Click "Code Visualization" to see step-by-step animation

## API Endpoints

- `GET /` - Main application page
- `POST /api/generate-code` - Generate code solution
- `POST /api/time-complexity` - Get time complexity analysis
- `POST /api/code-visualization` - Get visualization data
- `GET /api/sample-problems` - Get sample problems

## Project Structure

```
├── app.py                 # Main Flask application
├── requirements.txt       # Python dependencies
├── templates/
│   └── index.html        # Frontend template
└── README.md             # This file
```

## Technologies Used

- **Backend**: Flask (Python)
- **Frontend**: HTML, CSS, JavaScript
- **UI Framework**: Tailwind CSS
- **Code Editor**: Ace Editor
- **Charts**: Chart.js
- **Icons**: Font Awesome

## Example Usage

1. **QuickSort Example**:
   - Problem: "Implement QuickSort algorithm"
   - Algorithm Type: Sorting
   - Language: Python
   - Difficulty: Medium

2. **Binary Search Example**:
   - Problem: "Find element in sorted array using binary search"
   - Algorithm Type: Searching
   - Language: Python
   - Difficulty: Easy

3. **Dijkstra's Algorithm Example**:
   - Problem: "Find shortest path in graph using Dijkstra's algorithm"
   - Algorithm Type: Graph
   - Language: Python
   - Difficulty: Medium

## Features in Detail

### Code Generation
- Intelligent algorithm selection based on problem description
- Optimized, production-ready code
- Multiple programming language support
- Detailed comments and explanations

### Time Complexity Analysis
- Interactive charts comparing different complexity classes
- Best, average, and worst-case analysis
- Space complexity information
- Logarithmic scale visualization

### Code Visualization
- Step-by-step algorithm execution
- Interactive controls (play, pause, next, previous)
- Adjustable animation speed
- Visual highlighting of key elements
- Real-time code explanation

## Contributing

1. Fork the repository
2. Create a feature branch
3. Make your changes
4. Test thoroughly
5. Submit a pull request

## License

This project is open source and available under the MIT License.

## Support

For issues or questions, please open an issue in the repository or contact the development team. 