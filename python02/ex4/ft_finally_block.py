class GardenError(Exception):
    def __init__(self, message: str = "Unknown garden error") -> None:
        super().__init__(message)


class PlantError(GardenError):
    def __init__(self, plant: str):
        self.message = f"Invalid plant name to water: '{plant}'"
        super().__init__(self.message)


class WaterError(GardenError):
    def __init__(self, obj: str):
        self.message = f"Not enough water in the {obj}!"
        super().__init__(self.message)


def water_plant(plant_name: str):
    if plant_name != plant_name.capitalize():
        raise PlantError(plant_name)
    else:
        print(f"Watering {plant_name}: [OK]")


def test_watering_system() -> None:
    tab = ["Tomato", "Lettuce", "Carrots"]

    print("Testing valid plants...")

    try:
        print("Opening watering system")
        for i in range(3):
            water_plant(tab[i])
    except (PlantError) as e:
        print(f"Caught {e.__class__.__name__}: {e}")
        return
    finally:
        print("Closing watering system\n")
    tab[1] = "lettuce"

    print("Testing invalid plants...")
    try:
        print("Opening watering system")
        for i in range(3):
            water_plant(tab[i])
    except (PlantError) as e:
        print(f"Caught {e.__class__.__name__}: {e}")
        print(".. ending tests and returning to main")
        return
    finally:
        print("Closing watering system")


if __name__ == "__main__":
    print("=== Garden Watering System ===\n")
    test_watering_system()
    print("\nCleanup always happens, even with errors!")
