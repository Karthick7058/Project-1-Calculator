
CONVERSIONS = {
    "km_to_miles": 0.621371,
    "kg_to_pounds": 2.20462
}


def add(a,b):
    return a+b

def sub(a,b):
    return a-b

def mul(a,b):
    return a*b

def div(a,b):
    if b==0:
        return "Arithmetic Error. Cannot divide By Zero."
        
    else:
        return a/b

def km_to_miles(km):
    miles = km * CONVERSIONS["km_to_miles"]
    return miles

def celsius_to_fahrenheit(celsius):
    fahrenheit=((celsius*9)/5)+32
    return fahrenheit

def kg_to_pounds(kg):
    pounds = kg * CONVERSIONS["kg_to_pounds"]
    return pounds


def read_number(prompt):
    while True:
        try:
            number = float(input(prompt))
            return number
        except ValueError:
            print("Error! Wrong Input")


def main():
    print("================================")
    print("   INTERACTIVE CALCULATOR")
    print("================================")
    print("Welcome to Project 01!")

    while True:
        print("1.Addition\n")
        print("2.Subtraction\n")
        print("3.Multiplication\n")
        print("4.Division\n")
        print("5.Unit Conversion\n")
        print("6.Exit\n")

        choice=input("Choose an option: ")

        if choice=='1':
            print("Addition")
            num=read_number("Enter A Num: ")
            num2=read_number("Enter Another Number: ")
            print("Result:",add(num,num2))

        elif choice=='2':
            print("Subtraction: ")
            num=read_number("Enter A Num: ")
            num2=read_number("Enter Another Number: ")
            print("Result:",sub(num,num2))

        elif choice=='3':
            print("Multiplication: ")
            num=read_number("Enter A Num: ")
            num2=read_number("Enter Another Number: ")
            print("Result:",mul(num,num2))

        elif choice=='4':
            print("Division: ")
            num=read_number("Enter A Num: ")
            num2=read_number("Enter Another Number: ")
            print("Result:",div(num,num2))

        elif choice=='5':
            print("Unit Conversion: ")
            print("1.Kg to Pounds")
            print("2.Celsius to Fahrenheit")
            print("3.km to Miles")
            print("4. Back To Main Menu")

            choose=input("Enter  the choice:")

            if choose=='1':
                num=read_number("Enter KG: ")
                print("Pounds: ",kg_to_pounds(num))

            elif choose=='2':
                num=read_number("Enter Celsius: ")
                print("Fahrenheit: ",celsius_to_fahrenheit(num))

            elif choose=='3':
                num=read_number("Enter KM: ")
                print("Miles: ", km_to_miles(num))

            elif choose=='4':
                print("Backing...")
                continue

            else:
                print("Invalid input")

        elif choice=='6':
            print("Exiting... ")
            break

        else:
            print("Invalid Input")


if __name__ == "__main__":
    main()
