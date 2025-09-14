import unittest
from unittest.mock import patch, MagicMock
from main import Calculator, CalculatorUI

class TestCalculator(unittest.TestCase):

    def setUp(self):
        self.calculator = Calculator()

    def test_add_positive_floats(self):
        result = self.calculator.add(10.5, 5.2)
        self.assertEqual(result, 15.7)
        self.assertEqual(self.calculator.getResult(), 15.7)

    def test_add_positive_and_negative_floats(self):
        result = self.calculator.add(7.8, -3.1)
        self.assertEqual(result, 4.7)
        self.assertEqual(self.calculator.getResult(), 4.7)

    def test_subtract_positive_floats(self):
        result = self.calculator.subtract(10.5, 5.2)
        self.assertEqual(result, 5.3)
        self.assertEqual(self.calculator.getResult(), 5.3)

    def test_subtract_negative_floats(self):
        result = self.calculator.subtract(-5.0, -2.5)
        self.assertEqual(result, -2.5)
        self.assertEqual(self.calculator.getResult(), -2.5)

    def test_multiply_positive_floats(self):
        result = self.calculator.multiply(2.5, 4.0)
        self.assertEqual(result, 10.0)
        self.assertEqual(self.calculator.getResult(), 10.0)

    def test_multiply_positive_and_negative_floats(self):
        result = self.calculator.multiply(2.5, -4.0)
        self.assertEqual(result, -10.0)
        self.assertEqual(self.calculator.getResult(), -10.0)

    def test_divide_valid_quotient(self):
        result = self.calculator.divide(10.0, 2.0)
        self.assertEqual(result, 5.0)
        self.assertEqual(self.calculator.getResult(), 5.0)

    def test_divide_negative_numbers(self):
        result = self.calculator.divide(-10.0, 2.0)
        self.assertEqual(result, -5.0)
        self.assertEqual(self.calculator.getResult(), -5.0)

    def test_divide_by_zero_raises_value_error(self):
        with self.assertRaises(ValueError) as context:
            self.calculator.divide(10.0, 0.0)
        self.assertEqual(str(context.exception), "Cannot divide by zero")

    def test_get_result(self):
        self.calculator.add(5.0, 3.0)
        self.assertEqual(self.calculator.getResult(), 8.0)

    def test_clear_result(self):
        self.calculator.add(5.0, 3.0)
        self.calculator.clear()
        self.assertEqual(self.calculator.getResult(), 0.0)

class TestCalculatorUI(unittest.TestCase):

    def setUp(self):
        self.calculator = Calculator()
        self.ui = CalculatorUI(self.calculator)

    @patch('builtins.input', side_effect=['1', '10.0', '5.0', 'exit'])
    @patch('builtins.print')
    def test_add_operation_ui(self, mock_print, mock_input):
        self.ui.start()
        mock_print.assert_called_with('Exiting Calculator.')
        self.assertEqual(self.calculator.getResult(), 15.0)
        
    @patch('builtins.input', side_effect=['2', '10.0', '5.0', 'exit'])
    @patch('builtins.print')
    def test_subtract_operation_ui(self, mock_print, mock_input):
        self.ui.start()
        mock_print.assert_called_with('Exiting Calculator.')
        self.assertEqual(self.calculator.getResult(), 5.0)

    @patch('builtins.input', side_effect=['3', '10.0', '5.0', 'exit'])
    @patch('builtins.print')
    def test_multiply_operation_ui(self, mock_print, mock_input):
        self.ui.start()
        mock_print.assert_called_with('Exiting Calculator.')
        self.assertEqual(self.calculator.getResult(), 50.0)

    @patch('builtins.input', side_effect=['4', '10.0', '2.0', 'exit'])
    @patch('builtins.print')
    def test_divide_operation_ui(self, mock_print, mock_input):
        self.ui.start()
        mock_print.assert_called_with('Exiting Calculator.')
        self.assertEqual(self.calculator.getResult(), 5.0)

    @patch('builtins.input', side_effect=['4', '10.0', '0', 'exit'])
    @patch('builtins.print')
    def test_divide_by_zero_error_ui(self, mock_print, mock_input):
        self.ui.start()
        mock_print.assert_called_with('Exiting Calculator.')
        mock_print.assert_any_call('Error: Cannot divide by zero')

    @patch('builtins.input', side_effect=['clear', 'exit'])
    @patch('builtins.print')
    def test_clear_operation_ui(self, mock_print, mock_input):
        self.ui.start()
        mock_print.assert_called_with('Exiting Calculator.')
        self.assertEqual(self.calculator.getResult(), 0.0)
        mock_print.assert_any_call('Calculator cleared. Result is now 0.0')

    @patch('builtins.input', side_effect=['invalid', 'exit'])
    @patch('builtins.print')
    def test_invalid_choice_ui(self, mock_print, mock_input):
        self.ui.start()
        mock_print.assert_called_with('Exiting Calculator.')
        mock_print.assert_any_call('Invalid choice. Please try again.')

    @patch('builtins.input', side_effect=['1', 'abc', '10.0', '5.0', 'exit'])
    @patch('builtins.print')
    def test_invalid_number_input_ui(self, mock_print, mock_input):
        self.ui.start()
        mock_print.assert_called_with('Exiting Calculator.')
        mock_print.assert_any_call('Invalid input. Please enter a number.')
        self.assertEqual(self.calculator.getResult(), 15.0)

    @patch('builtins.input', side_effect=['exit'])
    @patch('builtins.print')
    def test_exit_ui(self, mock_print, mock_input):
        self.ui.start()
        mock_print.assert_called_with('Exiting Calculator.')

if __name__ == '__main__':
    unittest.main()