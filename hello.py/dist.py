distances = {
    "Voyager1": "163",
    "Voyager2": "136",
    "Pioneer":  "80 AU",
}


AU_IN_METERS = 149597870700


def convert(distance):
    parts = str(distance).strip().split()
    au = float(parts[0])
    meters = au * AU_IN_METERS
    return int(meters) if meters.is_integer() else meters


def main():
    spacecraft = input(" Enter a spacecraft: ")
    m = convert(distances[spacecraft])
    print(f"{m} m away")


if __name__ == "__main__":
    main()
                
