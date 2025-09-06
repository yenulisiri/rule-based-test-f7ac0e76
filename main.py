class Calculator:
    def __init__(self):
        self.result = 0
    
    def add(self, a, b):
        self.result = a + b
        return self.result
    
    def subtract(self, a, b):
        self.result = a - b
        return self.result
    
    def multiply(self, a, b):
        self.result = a * b
        return self.result
    
    def divide(self, a, b):
        if b == 0:
            raise ValueError("Cannot divide by zero")
        self.result = a / b
        return self.result
    
    def clear(self):
        self.result = 0
    
    def getResult(self):
        return self.result

class CalculatorUI:
    """CalculatorUI
    """
    def __init__(self):
        self.calculator = Calculator()
    
    def CalculatorUI(self):
        """CalculatorUI
        """
        # TODO: Implement method
        pass
    
    def start(self) -> None:
        """start
        """
        print("=== Welcome to Calculator ===")
        while True:
            try:
                self.showMenu()
                choice = input("Enter your choice (1-6): ").strip()
                
                if choice == '6':
                    print("Thank you for using Calculator!")
                    break
                elif choice == '5':
                    self.calculator.clear()
                    print("Calculator cleared!")
                elif choice in ['1', '2', '3', '4']:
                    self.performCalculation(choice)
                else:
                    print("Invalid choice! Please enter 1-6.")
            except KeyboardInterrupt:
                print("\nGoodbye!")
                break
            except Exception as e:
                print(f"Error: {e}")
    
    def showMenu(self) -> None:
        """showMenu
        """
        print("\n--- Calculator Menu ---")
        print("1. Addition (+)")
        print("2. Subtraction (-)")
        print("3. Multiplication (*)")
        print("4. Division (/)")
        print("5. Clear")
        print("6. Exit")
        print(f"Current result: {self.calculator.getResult()}")
    
    def getNumberInput(self, prompt: str) -> float:
        """getNumberInput method with parameters: prompt
        """
        while True:
            try:
                value = float(input(prompt))
                return value
            except ValueError:
                print("Please enter a valid number!")
    
    def performCalculation(self, choice: str) -> None:
        """performCalculation method with parameters: choice
        """
        num1 = self.getNumberInput("Enter first number: ")
        num2 = self.getNumberInput("Enter second number: ")
        
        if choice == '1':
            result = self.calculator.add(num1, num2)
            print(f"{num1} + {num2} = {result}")
        elif choice == '2':
            result = self.calculator.subtract(num1, num2)
            print(f"{num1} - {num2} = {result}")
        elif choice == '3':
            result = self.calculator.multiply(num1, num2)
            print(f"{num1} * {num2} = {result}")
        elif choice == '4':
            try:
                result = self.calculator.divide(num1, num2)
                print(f"{num1} / {num2} = {result}")
            except ValueError as e:
                print(f"Error: {e}")

if __name__ == '__main__':
    ui = CalculatorUI()
    ui.start()