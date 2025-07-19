# Recurrence Relation Solver and Visualizer

This project is a tool for analyzing and solving recurrence relations with visualization capabilities. It allows users to input linear recurrence relations along with their initial conditions, compute the terms of the sequence, and visualize the results.

## Features

- Input linear recurrence relations with initial conditions.
- Compute terms of the sequence both iteratively and recursively.
- Visualize the sequence terms as a graph over the index (n).
- Solve common recurrence relations such as Fibonacci, arithmetic, and geometric sequences.
- Compare exact solutions with numerical approximations.

## Installation

To get started with the project, you need to install the required dependencies. You can do this by running:

```
pip install -r requirements.txt
```

## Usage

1. Run the application by executing the main script:

   ```
   python src/main.py
   ```

2. Enter the desired recurrence relation and initial conditions in the GUI.
3. Click on the compute button to generate the sequence terms.
4. Use the visualize button to display the sequence graphically.

## Example

To solve the Fibonacci sequence, input the relation `a(n) = a(n-1) + a(n-2)` with initial conditions `a(0) = 0` and `a(1) = 1`. The application will compute the terms and visualize them.

## Contributing

Contributions are welcome! Please feel free to submit a pull request or open an issue for any suggestions or improvements.

## License

This project is licensed under the MIT License. See the LICENSE file for more details.