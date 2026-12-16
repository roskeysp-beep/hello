Words = {"Pair": 4, "Hair": 4, "Chair": 5, "Table": 5, "Computer": 8, "Python": 6, "Programming": 11}


def main():
    print("welcome to Spelling Bee!")
    for word, length in Words.items():
        print(f"{word}: {length} points")



main()