#!/usr/bin/env python3
"""
Test suite for the Math Calculator application.

Run with: pytest test_calculator.py
"""

import pytest
from calculator import MathCalculator


class TestMathCalculator:
    """Test cases for MathCalculator class."""
    
    def setup_method(self):
        """Set up test fixtures before each test method."""
        self.calc = MathCalculator()
    
    def test_basic_addition(self):
        """Test basic addition operations."""
        assert self.calc.evaluate("2 + 3") == 5
        assert self.calc.evaluate("10 + 20") == 30
        assert self.calc.evaluate("0 + 0") == 0
        assert self.calc.evaluate("-5 + 10") == 5
    
    def test_basic_subtraction(self):
        """Test basic subtraction operations."""
        assert self.calc.evaluate("5 - 3") == 2
        assert self.calc.evaluate("10 - 20") == -10
        assert self.calc.evaluate("0 - 5") == -5
        assert self.calc.evaluate("-5 - 3") == -8
    
    def test_basic_multiplication(self):
        """Test basic multiplication operations."""
        assert self.calc.evaluate("2 * 3") == 6
        assert self.calc.evaluate("4 * 5") == 20
        assert self.calc.evaluate("0 * 10") == 0
        assert self.calc.evaluate("-3 * 4") == -12
        assert self.calc.evaluate("-2 * -3") == 6
    
    def test_basic_division(self):
        """Test basic division operations."""
        assert self.calc.evaluate("6 / 2") == 3
        assert self.calc.evaluate("10 / 4") == 2.5
        assert self.calc.evaluate("0 / 5") == 0
        assert self.calc.evaluate("-10 / 2") == -5
        assert self.calc.evaluate("-10 / -2") == 5
    
    def test_division_by_zero(self):
        """Test division by zero handling."""
        with pytest.raises(ZeroDivisionError, match="Division by zero"):
            self.calc.evaluate("5 / 0")
        
        with pytest.raises(ZeroDivisionError, match="Division by zero"):
            self.calc.evaluate("(2 + 3) / (5 - 5)")
    
    def test_parentheses_simple(self):
        """Test simple parentheses operations."""
        assert self.calc.evaluate("(2 + 3) * 4") == 20
        assert self.calc.evaluate("2 * (3 + 4)") == 14
        assert self.calc.evaluate("(10 - 5) / (2 + 3)") == 1
    
    def test_parentheses_nested(self):
        """Test nested parentheses operations."""
        assert self.calc.evaluate("((2 + 3) * 4) / 2") == 10
        assert self.calc.evaluate("2 * ((3 + 4) - 1)") == 12
        assert self.calc.evaluate("(2 * (3 + 4)) - (5 * 2)") == 4
    
    def test_order_of_operations(self):
        """Test mathematical order of operations (PEMDAS)."""
        assert self.calc.evaluate("2 + 3 * 4") == 14  # Not 20
        assert self.calc.evaluate("10 - 2 * 3") == 4   # Not 24
        assert self.calc.evaluate("2 * 3 + 4 * 5") == 26
        assert self.calc.evaluate("20 / 4 + 3 * 2") == 11
    
    def test_complex_expressions(self):
        """Test complex mathematical expressions."""
        assert self.calc.evaluate("(1 + 2) * 3 / 4") == 2.25
        assert self.calc.evaluate("2 + 3 * (4 - 1) / 3") == 5
        assert self.calc.evaluate("((5 + 3) * 2 - 4) / (3 + 1)") == 3
    
    def test_unary_operators(self):
        """Test unary plus and minus operators."""
        assert self.calc.evaluate("-5") == -5
        assert self.calc.evaluate("+5") == 5
        assert self.calc.evaluate("-(2 + 3)") == -5
        assert self.calc.evaluate("+(4 * 2)") == 8
        assert self.calc.evaluate("-(-5)") == 5
    
    def test_decimal_numbers(self):
        """Test operations with decimal numbers."""
        assert self.calc.evaluate("1.5 + 2.5") == 4.0
        assert self.calc.evaluate("3.14 * 2") == 6.28
        assert self.calc.evaluate("10.5 / 3") == 3.5
        assert abs(self.calc.evaluate("0.1 + 0.2") - 0.3) < 1e-10
    
    def test_whitespace_handling(self):
        """Test that whitespace is handled correctly."""
        assert self.calc.evaluate("2+3") == 5
        assert self.calc.evaluate(" 2 + 3 ") == 5
        assert self.calc.evaluate("2  *  3") == 6
        assert self.calc.evaluate("\t5\n+\r3\t") == 8
    
    def test_empty_expression(self):
        """Test empty expression handling."""
        with pytest.raises(ValueError, match="Empty expression"):
            self.calc.evaluate("")
        
        with pytest.raises(ValueError, match="Empty expression"):
            self.calc.evaluate("   ")
    
    def test_invalid_expressions(self):
        """Test various invalid expressions."""
        invalid_expressions = [
            "2 +",           # Incomplete expression
            "* 3",           # Missing left operand
            "2 3",           # Missing operator
            "2 + + 3",       # Double operator
            "(2 + 3",        # Unmatched parenthesis
            "2 + 3)",        # Unmatched parenthesis
            "2 + ()",        # Empty parentheses
            "abc",           # Variables not supported
            "2 ^ 3",         # Unsupported operator
            "2 % 3",         # Unsupported operator
            "sqrt(4)",       # Function calls not supported
        ]
        
        for expr in invalid_expressions:
            with pytest.raises(ValueError):
                self.calc.evaluate(expr)
    
    def test_last_result_tracking(self):
        """Test that last result is tracked correctly."""
        assert self.calc.last_result is None
        
        result1 = self.calc.evaluate("2 + 3")
        assert self.calc.last_result == result1 == 5
        
        result2 = self.calc.evaluate("10 * 2")
        assert self.calc.last_result == result2 == 20
    
    def test_large_numbers(self):
        """Test operations with large numbers."""
        assert self.calc.evaluate("1000000 + 2000000") == 3000000
        assert self.calc.evaluate("999999 * 1000001") == 999999999999
    
    def test_very_small_numbers(self):
        """Test operations with very small numbers."""
        result = self.calc.evaluate("0.000001 + 0.000002")
        assert abs(result - 0.000003) < 1e-10
        
        result = self.calc.evaluate("0.1 * 0.1")
        assert abs(result - 0.01) < 1e-10


if __name__ == "__main__":
    pytest.main([__file__])