class Calculator:
    def __init__(self, result: float=0.0):
        self.result = result
    def __init__(self):
        self.result = 0.0
    def add(self, a: float, b: float) -> float:
        self.result = a + b
        return self.result
    def subtract(self, a: float, b: float) -> float:
        self.result = a - b
        return self.result
    def multiply(self, a: float, b: float) -> float:
        self.result = a * b
        return self.result
    def divide(self, a: float, b: float) -> float:
        if b == 0:
            raise ValueError("Cannot divide by zero")
        self.result = a / b
        return self.result
    def getResult(self) -> float:
        return self.result
    def clear(self) -> None:
        self.result = 0.0

class CalculatorUI:
    def __init__(self, calculator: Calculator=None):
        self.calculator = calculator
    def __init__(self):
        self.calculator = Calculator()
    def start(self) -> None:
        print("Calculator started. Type 'exit' to quit.")
        while True:
            self.showMenu()
            choice = input("Enter your choice: ").strip().lower()
            if choice == 'exit':
                print("Exiting Calculator.")
                break
            elif choice == 'clear':
                self.calculator.clear()
                print("Calculator cleared. Result is now 0.0")
            else:
                self.performCalculation(choice)
    def showMenu(self) -> None:
        print("\n--- Calculator Menu ---")
        print("Current result: " + str(self.calculator.getResult()))
        print("1. Add")
        print("2. Subtract")
        print("3. Multiply")
        print("4. Divide")
        print("Type 'clear' to reset")
        print("Type 'exit' to quit")
        print("-----------------------")
    def getNumberInput(self, prompt: str) -> float:
        while True:
            try:
                return float(input(prompt))
            except ValueError:
                print("Invalid input. Please enter a number.")
    def performCalculation(self, choice: str) -> None:
        try:
            if choice in ['1', 'add']:
                num1 = self.getNumberInput("Enter first number: ")
                num2 = self.getNumberInput("Enter second number: ")
                result = self.calculator.add(num1, num2)
                print(f"Result: {num1} + {num2} = {result}")
            elif choice in ['2', 'subtract']:
                num1 = self.getNumberInput("Enter first number: ")
                num2 = self.getNumberInput("Enter second number: ")
                result = self.calculator.subtract(num1, num2)
                print(f"Result: {num1} - {num2} = {result}")
            elif choice in ['3', 'multiply']:
                num1 = self.getNumberInput("Enter first number: ")
                num2 = self.getNumberInput("Enter second number: ")
                result = self.calculator.multiply(num1, num2)
                print(f"Result: {num1} * {num2} = {result}")
            elif choice in ['4', 'divide']:
                num1 = self.getNumberInput("Enter first number: ")
                num2 = self.getNumberInput("Enter second number: ")
                result = self.calculator.divide(num1, num2)
                print(f"Result: {num1} / {num2} = {result}")
            else:
                print("Invalid choice. Please try again.")
        except ValueError as e:
            print(f"Error: {e}")
        except Exception as e:
            print(f"An unexpected error occurred: {e}")

if __name__ == "__main__":
    calculator = Calculator()
    try:
        calculator_ui = CalculatorUI(calculator)
    except TypeError:
        calculator_ui = CalculatorUI()
    if hasattr(calculator_ui, 'calculator') and getattr(calculator_ui, 'calculator', None) is None:
        setattr(calculator_ui, 'calculator', calculator)
    if hasattr(calculator_ui, 'start') and callable(getattr(calculator_ui, 'start')):
        calculator_ui.start()

