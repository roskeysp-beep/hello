name = input("What is your name? ")
match name:
    case "Alice":
        print("Hello, Alice!")
    case "Bob":
        print("Hello, Bob!")
    case _:
        print(f"Hello, {name}!")
