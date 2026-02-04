#!/usr/bin/env python3
"""
Python Math Calculator Console Application

A safe calculator that evaluates mathematical expressions using AST parsing.
Supports +, -, *, / operators and parentheses for order of operations.
"""

import ast
import operator
from typing import Union


class MathCalculator:
    """Safe mathematical expression calculator using AST parsing."""
    
    # Supported operators
    OPERATORS = {
        ast.Add: operator.add,
        ast.Sub: operator.sub,
        ast.Mult: operator.mul,
        ast.Div: operator.truediv,
        ast.USub: operator.neg,
        ast.UAdd: operator.pos,
    }
    
    def __init__(self):
        self.last_result = None
    
    def evaluate(self, expression: str) -> float:
        """
        Safely evaluate a mathematical expression.
        
        Args:
            expression: String containing mathematical expression
            
        Returns:
            float: Result of the calculation
            
        Raises:
            ValueError: If expression is invalid or contains unsupported operations
            ZeroDivisionError: If division by zero is attempted
        """
        if not expression or not expression.strip():
            raise ValueError("Empty expression")
        
        try:
            # Parse the expression into an AST
            tree = ast.parse(expression.strip(), mode='eval')
            result = self._eval_node(tree.body)
            self.last_result = result
            return result
        except SyntaxError as e:
            raise ValueError(f"Invalid expression syntax: {e}")
        except Exception as e:
            if isinstance(e, (ValueError, ZeroDivisionError)):
                raise
            raise ValueError(f"Error evaluating expression: {e}")
    
    def _eval_node(self, node) -> Union[int, float]:
        """
        Recursively evaluate AST nodes.
        
        Args:
            node: AST node to evaluate
            
        Returns:
            Union[int, float]: Numeric result
            
        Raises:
            ValueError: If node type is not supported
            ZeroDivisionError: If division by zero is attempted
        """
        if isinstance(node, ast.Constant):  # Python 3.8+
            if isinstance(node.value, (int, float)):
                return node.value
            else:
                raise ValueError(f"Unsupported constant type: {type(node.value)}")
        
        elif isinstance(node, ast.Num):  # Python < 3.8 compatibility
            return node.n
        
        elif isinstance(node, ast.BinOp):
            left = self._eval_node(node.left)
            right = self._eval_node(node.right)
            op_func = self.OPERATORS.get(type(node.op))
            
            if op_func is None:
                raise ValueError(f"Unsupported operator: {type(node.op).__name__}")
            
            # Check for division by zero
            if isinstance(node.op, ast.Div) and right == 0:
                raise ZeroDivisionError("Division by zero")
            
            return op_func(left, right)
        
        elif isinstance(node, ast.UnaryOp):
            operand = self._eval_node(node.operand)
            op_func = self.OPERATORS.get(type(node.op))
            
            if op_func is None:
                raise ValueError(f"Unsupported unary operator: {type(node.op).__name__}")
            
            return op_func(operand)
        
        else:
            raise ValueError(f"Unsupported node type: {type(node).__name__}")


def main():
    """
    Main console application loop.
    """
    calculator = MathCalculator()
    
    print("Python Math Calculator")
    print("======================\n")
    print("Supported operations: +, -, *, /")
    print("Supports parentheses for order of operations")
    print("Examples: '2+3*4', '(1+2)*3/4', '-5+10'")
    print("Type 'quit' or 'exit' to quit\n")
    
    while True:
        try:
            # Get user input
            expression = input("Enter expression: ").strip()
            
            # Check for quit commands
            if expression.lower() in ['quit', 'exit', 'q']:
                print("Goodbye!")
                break
            
            # Skip empty input
            if not expression:
                continue
            
            # Evaluate expression
            result = calculator.evaluate(expression)
            
            # Display result
            print(f"Result: {result}")
            
            # Show formatted result for cleaner display
            if isinstance(result, float) and result.is_integer():
                print(f"       = {int(result)}\n")
            else:
                print(f"       = {result:.6g}\n")
        
        except ValueError as e:
            print(f"Error: {e}\n")
        except ZeroDivisionError as e:
            print(f"Math Error: {e}\n")
        except KeyboardInterrupt:
            print("\nGoodbye!")
            break
        except Exception as e:
            print(f"Unexpected error: {e}\n")


if __name__ == "__main__":
    main()