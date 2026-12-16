def main():
    print_square(3)


def print_square(size):
    for _ in range(size):
        print_row(size)

def print_row(width):
    for _ in range(width):
        print("#", end="")
    print()



main()