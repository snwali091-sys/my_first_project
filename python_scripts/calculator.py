def calculator():
    """A simple calculator with four basic operations"""
    
    print("Basic Calculator")
    print("Operations: + (add), - (subtract), * (multiply), / (divide)")
    print("Type 'quit' to exit")
    print("-" *40)
    
    while True:
        try:
            # Get user input
            num1 = input("Enter first number (or 'quit' to exit): ")
            if num1.lower() == 'quit':
                print("Goodbye!")
                break
            
            operator = input("Enter operation (+, -, *, /): ")
            if operator.lower() == 'quit':
                print("Goodbye!")
                break
            
            num2 = input("Enter second number (or 'quit' to exit): ")
            if num2.lower() == 'quit':
                print("Goodbye!")
                break
            
            # Convert to float
            num1 = float(num1)
            num2 = float(num2)
            
            # Perform calculation
            if operator == '+':
                result = num1 + num2
                operation = "addition"
            elif operator == '-':
                result = num1 - num2
                operation = "subtraction"
            elif operator == '*':
                result = num1 * num2
                operation = "multiplication"
            elif operator == '/':
                if num2 == 0:
                    print("Error: Division by zero is not allowed!")
                    continue
                result = num1 / num2
                operation = "division"
            else:
                print(f"Error: '{operator}' is not a valid operation")
                continue
            
            # Display result
            print(f"Result of {operation}: {num1} {operator} {num2} = {result}")
            print("-" * 40)
            
        except ValueError:
            print("Error: Please enter valid numbers!")
        except KeyboardInterrupt:
            print("\nGoodbye!")
            break

# Run the calculator
if __name__ == "__main__":
    calculator()