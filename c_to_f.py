import sys

def celsius_to_fahrenheit(celsius):
    return (celsius * 9/5) + 32


def main():
    celsius = 25.0
    if len(sys.argv) == 2:
        celsius = float(sys.argv[1])

    fahrenheit = celsius_to_fahrenheit(celsius)
    print(f"{celsius} degrees Celsius is {fahrenheit} degrees Fahrenheit.")


if __name__ == "__main__":
    main()
