# Python Math Calculator

A safe and user-friendly console calculator application that evaluates mathematical expressions using Abstract Syntax Tree (AST) parsing.

## Features

- **Safe Expression Evaluation**: Uses AST parsing instead of `eval()` for security
- **Basic Operations**: Supports +, -, *, / operators
- **Parentheses Support**: Handles parentheses for controlling order of operations
- **Error Handling**: Comprehensive error handling for invalid expressions
- **User-Friendly Interface**: Interactive console with clear prompts and error messages
- **Comprehensive Testing**: Full test suite with pytest

## Supported Operations

- Addition: `+`
- Subtraction: `-`
- Multiplication: `*`
- Division: `/`
- Unary operators: `+`, `-`
- Parentheses: `(`, `)`
- Decimal numbers: `3.14`, `0.5`, etc.

## Installation

1. Clone the repository:
```bash
git clone https://github.com/collSteve/python-math-calculator.git
cd python-math-calculator
```

2. (Optional) Install testing dependencies:
```bash
pip install -r requirements.txt
```

## Usage

### Running the Calculator

```bash
python calculator.py
```

### Example Session

```
Python Math Calculator
======================

Supported operations: +, -, *, /
Supports parentheses for order of operations
Examples: '2+3*4', '(1+2)*3/4', '-5+10'
Type 'quit' or 'exit' to quit

Enter expression: 2 + 3 * 4
Result: 14
       = 14

Enter expression: (1+2)*3/4
Result: 2.25
       = 2.25

Enter expression: -5 + 10
Result: 5
       = 5

Enter expression: quit
Goodbye!
```

### Programmatic Usage

```python
from calculator import MathCalculator

calc = MathCalculator()

# Basic operations
result = calc.evaluate("2 + 3 * 4")  # Returns 14
result = calc.evaluate("(1+2)*3/4")  # Returns 2.25

# Error handling
try:
    result = calc.evaluate("5 / 0")
except ZeroDivisionError:
    print("Cannot divide by zero!")

try:
    result = calc.evaluate("invalid expression")
except ValueError as e:
    print(f"Invalid expression: {e}")
```

## Testing

Run the test suite:

```bash
pytest test_calculator.py
```

Run tests with coverage:

```bash
pytest test_calculator.py --cov=calculator
```

Run tests with verbose output:

```bash
pytest test_calculator.py -v
```

## Test Coverage

The test suite covers:

- ✅ Basic arithmetic operations (+, -, *, /)
- ✅ Order of operations (PEMDAS)
- ✅ Parentheses handling (simple and nested)
- ✅ Unary operators (+, -)
- ✅ Decimal number support
- ✅ Division by zero error handling
- ✅ Invalid expression error handling
- ✅ Empty expression handling
- ✅ Whitespace handling
- ✅ Large and small number support
- ✅ Complex expression evaluation

## Architecture

### Security

This calculator uses Python's `ast` (Abstract Syntax Tree) module to safely parse and evaluate mathematical expressions. Unlike `eval()`, this approach:

- Only allows mathematical operations
- Prevents code injection attacks
- Restricts available operations to a safe subset
- Provides better error handling and reporting

### Error Handling

The calculator handles various error conditions:

- **Syntax Errors**: Invalid expression syntax
- **Division by Zero**: Mathematical impossibility
- **Unsupported Operations**: Variables, functions, etc.
- **Empty Expressions**: Blank input
- **Invalid Operators**: Unsupported mathematical operations

## Examples

### Valid Expressions

```python
# Basic arithmetic
"2 + 3"           # → 5
"10 - 4"          # → 6
"3 * 7"           # → 21
"15 / 3"          # → 5.0

# Order of operations
"2 + 3 * 4"       # → 14 (not 20)
"(2 + 3) * 4"     # → 20

# Complex expressions
"(1+2)*3/4"       # → 2.25
"2 * (3 + 4) - 5" # → 9

# Unary operators
"-5"               # → -5
"-(2 + 3)"        # → -5
"+10"              # → 10

# Decimal numbers
"3.14 * 2"        # → 6.28
"10.5 / 2"        # → 5.25
```

### Invalid Expressions

```python
# These will raise ValueError:
"2 +"              # Incomplete expression
"2 3"              # Missing operator
"abc"              # Variables not supported
"2 ^ 3"            # Unsupported operator
"sqrt(4)"          # Functions not supported
"(2 + 3"           # Unmatched parenthesis

# This will raise ZeroDivisionError:
"5 / 0"            # Division by zero
```

## Requirements

- Python 3.6+
- pytest (for running tests)

## License

MIT License - see LICENSE file for details.

## Contributing

1. Fork the repository
2. Create a feature branch
3. Add tests for new functionality
4. Ensure all tests pass
5. Submit a pull request

## Changelog

### v1.0.0
- Initial release
- Basic arithmetic operations
- Parentheses support
- AST-based safe evaluation
- Comprehensive error handling
- Full test suite
- Interactive console interface