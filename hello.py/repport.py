def main():
    spacecraft = {"name": "Jameswebb Space Telescope", "type": "telescope", "year": 2021}
    print(create_report(spacecraft))


def create_report(spacecraft):
    return (
        "=========== REPPORT ===========\n"
        f"Name: {spacecraft['name']}\n"
        f"Type: {spacecraft['type']}\n"
        f"Year: {spacecraft['year']}"
    )


if __name__ == "__main__":
    main()



          