import math

# Function to calculate area of a circle
def circle_area():
    r = float(input("Enter radius: "))
    result = math.pi * (r ** 2)
    print(f"Circle area = {result:.2f}")

# Function to calculate area of a rectangle
def rectangle_area():
    l = float(input("Enter length: "))
    w = float(input("Enter width: "))
    result = l * w
    print(f"Rectangle area = {result:.2f}")

# Function to calculate area of a triangle using Heron's formula
def triangle_area():
    a = float(input("Enter side A: "))
    b = float(input("Enter side B: "))
    c = float(input("Enter side C: "))

    # Semi-perimeter
    s = (a + b + c) / 2

    # Heron's formula
    result = math.sqrt(s * (s - a) * (s - b) * (s - c))
    print(f"Triangle area = {result:.2f}")

# Main program loop
def run_calculator():
    print("=== Shape Area Calculator ===")

    while True:
        print("\nSelect an option:")
        print("1 -> Circle")
        print("2 -> Rectangle")
        print("3 -> Triangle")
        print("0 -> Quit")

        option = input("Your choice: ")

        if option == "1":
            circle_area()
        elif option == "2":
            rectangle_area()
        elif option == "3":
            triangle_area()
        elif option == "0":
            print("Thanks for using the calculator!")
            break
        else:
            print("Invalid option. Please try again.")

# Program entry point
if __name__ == "__main__":
    run_calculator()
