distances = {
    "voyager": 17.5,
    "pioneer": 12.0,
    "new_horizons": 50.0,
}





def main():
    spacecraft_name = input("Enter the name of the spacecraft: ")
    distance = (spacecraft_name)
    if distance is not None:
        print(f"The distance of {spacecraft_name} is {distance} billion kilometers.")
    else:
        print(f"Distance for {spacecraft_name} is not available.")



distance = ("voyager")
print(f"The distance of Voyager is {distance} billion kilometers.")