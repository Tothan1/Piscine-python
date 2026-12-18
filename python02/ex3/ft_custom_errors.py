class GardenError(Exception):
    def __init__(self, message: str = "Unknown garden error") -> None:
        Exception().__init__(message)


class PlantError(GardenError):
    def __init__(self, plant: str):
        self.message = f"The {plant} plant is wilting!"
        Exception().__init__(self.message)


class WaterError(GardenError):
    def __init__(self, obj: str):
        self.message = f"Not enough water in the {obj}!"
        Exception().__init__(self.message)


def Water(nb: int):
    if nb == 0:
        raise WaterError("tank")


def Plant(nb: int):
    if nb == 0:
        raise PlantError("tomato")


def test_custom_error() -> None:
    print("Testing PlantError...")
    try:
        Plant(0)
        print("Operation completed successfully")
    except (PlantError) as e:
        print(f"Caught {e.__class__.__name__}: {e}")

    print("\nTesting WaterError...")
    try:
        Water(0)
        print("Operation completed successfully")
    except (WaterError) as e:
        print(f"Caught {e.__class__.__name__}: {e}")

    print("\nTesting catching all garden errors...")
    try:
        Plant(0)
        print("Operation completed successfully")
    except (GardenError) as e:
        print(f"Caught GardenError: {e}")
    try:
        Water(0)
        print("Operation completed successfully")
    except (GardenError) as e:
        print(f"Caught GardenError: {e}")


if __name__ == "__main__":
    print("=== Custom Garden Errors Demo ===")
    test_custom_error()
    print("\nAll custom error types work correctly!")
