def main():
    history = []

    while True:
        action = input("Action")

        if action == "Undo":
            undone = history.pop()
            print(f"Undone: {undone}")



main()

 