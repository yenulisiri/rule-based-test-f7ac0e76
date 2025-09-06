import unittest
from unittest.mock import patch, MagicMock
from io import StringIO

from main import Calculator, CalculatorUI  # Import actual classes from rule-based code

class TestCalculator(unittest.TestCase):
    def setUp(self):
        self.calculator = Calculator()

    def test_add_positive_numbers(self):
        result = self.calculator.add(5, 3)
        self.assertEqual(result, 8)
        self.assertEqual(self.calculator.getResult(), 8)

    def test_add_negative_numbers(self):
        result = self.calculator.add(-5, -3)
        self.assertEqual(result, -8)
        self.assertEqual(self.calculator.getResult(), -8)

    def test_add_mixed_numbers(self):
        result = self.calculator.add(5, -3)
        self.assertEqual(result, 2)
        self.assertEqual(self.calculator.getResult(), 2)

    def test_add_zero(self):
        result = self.calculator.add(5, 0)
        self.assertEqual(result, 5)
        self.assertEqual(self.calculator.getResult(), 5)

    def test_subtract_positive_numbers(self):
        result = self.calculator.subtract(5, 3)
        self.assertEqual(result, 2)
        self.assertEqual(self.calculator.getResult(), 2)

    def test_subtract_negative_numbers(self):
        result = self.calculator.subtract(-5, -3)
        self.assertEqual(result, -2)
        self.assertEqual(self.calculator.getResult(), -2)

    def test_subtract_mixed_numbers(self):
        result = self.calculator.subtract(5, -3)
        self.assertEqual(result, 8)
        self.assertEqual(self.calculator.getResult(), 8)

    def test_subtract_zero(self):
        result = self.calculator.subtract(5, 0)
        self.assertEqual(result, 5)
        self.assertEqual(self.calculator.getResult(), 5)

    def test_multiply_positive_numbers(self):
        result = self.calculator.multiply(5, 3)
        self.assertEqual(result, 15)
        self.assertEqual(self.calculator.getResult(), 15)

    def test_multiply_negative_numbers(self):
        result = self.calculator.multiply(-5, -3)
        self.assertEqual(result, 15)
        self.assertEqual(self.calculator.getResult(), 15)

    def test_multiply_mixed_numbers(self):
        result = self.calculator.multiply(5, -3)
        self.assertEqual(result, -15)
        self.assertEqual(self.calculator.getResult(), -15)

    def test_multiply_zero(self):
        result = self.calculator.multiply(5, 0)
        self.assertEqual(result, 0)
        self.assertEqual(self.calculator.getResult(), 0)

    def test_divide_positive_numbers(self):
        result = self.calculator.divide(6, 3)
        self.assertEqual(result, 2)
        self.assertEqual(self.calculator.getResult(), 2)

    def test_divide_negative_numbers(self):
        result = self.calculator.divide(-6, -3)
        self.assertEqual(result, 2)
        self.assertEqual(self.calculator.getResult(), 2)

    def test_divide_mixed_numbers(self):
        result = self.calculator.divide(6, -3)
        self.assertEqual(result, -2)
        self.assertEqual(self.calculator.getResult(), -2)

    def test_divide_by_zero(self):
        with self.assertRaises(ValueError):
            self.calculator.divide(10, 0)

    def test_clear(self):
        self.calculator.add(5, 3)
        self.calculator.clear()
        self.assertEqual(self.calculator.getResult(), 0)

    def test_get_result(self):
        self.calculator.add(5, 3)
        result = self.calculator.getResult()
        self.assertEqual(result, 8)

class TestCalculatorUI(unittest.TestCase):
    def setUp(self):
        self.ui = CalculatorUI()

    @patch('builtins.input', side_effect=['1', '5', '3', '6'])
    @patch('sys.stdout', new_callable=StringIO)
    def test_addition_operation(self, mock_stdout, mock_input):
        self.ui.start()
        self.assertIn("5.0 + 3.0 = 8.0", mock_stdout.getvalue())
        self.assertIn("Thank you for using Calculator!", mock_stdout.getvalue())

    @patch('builtins.input', side_effect=['2', '5', '3', '6'])
    @patch('sys.stdout', new_callable=StringIO)
    def test_subtraction_operation(self, mock_stdout, mock_input):
        self.ui.start()
        self.assertIn("5.0 - 3.0 = 2.0", mock_stdout.getvalue())
        self.assertIn("Thank you for using Calculator!", mock_stdout.getvalue())

    @patch('builtins.input', side_effect=['3', '5', '3', '6'])
    @patch('sys.stdout', new_callable=StringIO)
    def test_multiplication_operation(self, mock_stdout, mock_input):
        self.ui.start()
        self.assertIn("5.0 * 3.0 = 15.0", mock_stdout.getvalue())
        self.assertIn("Thank you for using Calculator!", mock_stdout.getvalue())

    @patch('builtins.input', side_effect=['4', '6', '3', '6'])
    @patch('sys.stdout', new_callable=StringIO)
    def test_division_operation(self, mock_stdout, mock_input):
        self.ui.start()
        self.assertIn("6.0 / 3.0 = 2.0", mock_stdout.getvalue())
        self.assertIn("Thank you for using Calculator!", mock_stdout.getvalue())

    @patch('builtins.input', side_effect=['4', '6', '0', '6'])
    @patch('sys.stdout', new_callable=StringIO)
    def test_division_by_zero_error(self, mock_stdout, mock_input):
        self.ui.start()
        self.assertIn("Error: Cannot divide by zero", mock_stdout.getvalue())
        self.assertIn("Thank you for using Calculator!", mock_stdout.getvalue())

    @patch('builtins.input', side_effect=['5', '1', '5', '3', '6'])
    @patch('sys.stdout', new_callable=StringIO)
    def test_clear_operation(self, mock_stdout, mock_input):
        self.ui.start()
        self.assertIn("Calculator cleared!", mock_stdout.getvalue())
        self.assertIn("5.0 + 3.0 = 8.0", mock_stdout.getvalue())
        self.assertIn("Thank you for using Calculator!", mock_stdout.getvalue())

    @patch('builtins.input', side_effect=['7', '6'])
    @patch('sys.stdout', new_callable=StringIO)
    def test_invalid_choice(self, mock_stdout, mock_input):
        self.ui.start()
        self.assertIn("Invalid choice! Please enter 1-6.", mock_stdout.getvalue())
        self.assertIn("Thank you for using Calculator!", mock_stdout.getvalue())

    @patch('builtins.input', side_effect=['a', '1', '5', '3', '6'])
    @patch('sys.stdout', new_callable=StringIO)
    def test_invalid_number_input(self, mock_stdout, mock_input):
        self.ui.start()
        self.assertIn("Please enter a valid number!", mock_stdout.getvalue())
        self.assertIn("5.0 + 3.0 = 8.0", mock_stdout.getvalue())
        self.assertIn("Thank you for using Calculator!", mock_stdout.getvalue())

    @patch('builtins.input', side_effect=['6'])
    @patch('sys.stdout', new_callable=StringIO)
    def test_exit_operation(self, mock_stdout, mock_input):
        self.ui.start()
        self.assertIn("Thank you for using Calculator!", mock_stdout.getvalue())

    @patch('builtins.input', side_effect=[KeyboardInterrupt])
    @patch('sys.stdout', new_callable=StringIO)
    def test_keyboard_interrupt(self, mock_stdout, mock_input):
        self.ui.start()
        self.assertIn("Goodbye!", mock_stdout.getvalue())

if __name__ == '__main__':
    unittest.main()