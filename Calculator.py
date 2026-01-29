history = "history.txt"

def show_history():
    with open(history, "r") as file:
        lines = file.readlines()
        if not lines:
            print("No History Available.")
        else:
            for line in lines:
                print(line.strip())

def clear_history():
    with open(history, "w"):
        pass
    print("History Cleared Successfully.")

def save_history(equation, result):
    with open(history, "a") as file:
        file.write(f"{equation} = {result}\n")

def calculator(user_input):
    parts = user_input.split()

    if len(parts) != 3:
        print("Invalid Input Format. Example: 5 + 3")
        return

    try:
        num1 = float(parts[0])
        operator = parts[1]
        num2 = float(parts[2])
    except ValueError:
        print("Invalid Numbers")
        return

    if operator == "+":
        result = num1 + num2
    elif operator == "-":
        result = num1 - num2
    elif operator == "*":
        result = num1 * num2
    elif operator == "/":
        if num2 == 0:
            print("Error: Division by zero")
            return
        result = num1 / num2
    else:
        print("Invalid Operator")
        return

    if result.is_integer():
        result = int(result)

    print("Result:", result)
    save_history(user_input, result)

def main():
    while True:
        user_input = input(
            "Enter calculation (+ - * /) or commands (history, clear, exit): "
        ).lower()

        if user_input == "history":
            show_history()
        elif user_input == "clear":
            clear_history()
        elif user_input == "exit":
            print("Exiting Calculator. Goodbye!")
            break
        else:
            calculator(user_input)

main()
