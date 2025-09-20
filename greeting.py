def greeting():
    name = input("Enter your name: ")
    age = input("Enter your age: ")

    if not age.isdigit():
        print("Please enter a valid age (number only)")
        return
    print(f"Hello, {name}! You are {age} years old.")   

if __name__ == "__main__":
    greeting()