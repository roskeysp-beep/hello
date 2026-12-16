def main():
    counts = {}
    while True:
        word = input("Enter a word (or 'exit' to quit): ")
        if word == 'exit':
            break
        counts[word] = counts.get(word, 0) + 1
    print(counts)


main()
