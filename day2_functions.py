def add(a, b):
    return a + b


def subtract(a, b):
    return a - b


def multiply(a, b):
    return a * b

# This function safely handles division and avoids ZeroDivisionError

def safe_divide(a, b):
    if b == 0:
        return "Error: division by zero"
    return a / b


def main():
    print("Add:", add(5, 3))
    print("Subtract:", subtract(10, 4))
    print("Multiply:", multiply(2, 6))
    print("Safe Divide:", safe_divide(8, 2))
    print("Safe Divide:", safe_divide(5, 0))


if __name__ == "__main__":
    main()
