import math


def get_player_pos() -> tuple[float, float, float]:
    while 1:
        user_input = input(
            "Enter new coordinates as floats in format 'x,y,z': ")
        try:
            x, y, z = user_input.split(",")
        except ValueError:
            print("Invalid syntax")
            continue

        values: list[float] = []
        valid = True
        for part in (x, y, z):
            try:
                values.append(float(part))
            except ValueError as e:
                print(f"Error on parameter '{part}': {e}")
                valid = False
                break
        if valid:
            return (values[0], values[1], values[2])


if __name__ == "__main__":
    print("=== Game Coordinate System ===\n")
    print("Get a first set of coordinates")
    coordinate1: tuple
    coordinate2: tuple
    distanceCenter: float
    distanceBetween2Coordinate: float
    coordinate1 = get_player_pos()
    print(f"Got a first tuple: {coordinate1}")
    print(
        f"It includes: X={coordinate1[0]},"
        f" Y={coordinate1[1]}, Z={coordinate1[2]}"
    )
    distanceCenter = math.sqrt((coordinate1[0] - 0)**2 +
                               (coordinate1[1] - 0)**2 +
                               (coordinate1[2] - 0)**2)
    print(f"Distance to center: {round(distanceCenter)}\n")
    coordinate2 = get_player_pos()
    distanceBetween2Coordinate = math.sqrt(
        (coordinate1[0] - coordinate2[0])**2 +
        (coordinate1[1] - coordinate2[1])**2 +
        (coordinate1[2] - coordinate2[2])**2)
    print(
        f"Distance between the 2 sets of"
        f"coordinates: {round(distanceBetween2Coordinate)}"
    )
