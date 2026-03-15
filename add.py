# add.py
def add_two_numbers(a, b):
    return a + b

def main():
    x = float(input("Enter first number: "))
    y = float(input("Enter second number: "))
    result = add_two_numbers(x, y)
    print("Sum:", result)

if __name__ == "__main__":
    main()