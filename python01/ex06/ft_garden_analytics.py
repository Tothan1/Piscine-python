class Plant:
    _name: str
    _height: float
    _AgeDay: int

    class _Stats:
        _callGrow: int
        _callShow: int
        _callAge: int

        def __init__(self) -> None:
            self._callGrow = 0
            self._callShow = 0
            self._callAge = 0

        def count_grow(self) -> None:
            self._callGrow += 1

        def count_age(self) -> None:
            self._callAge += 1

        def count_show(self) -> None:
            self._callShow += 1

        def display(self) -> None:
            print(
                f"Stats: {self._callGrow} grow, "
                f"{self._callAge} age, {self._callShow} show"
                )

    def __init__(self, name: str, height: float, AgeDay: int):
        self._name = name
        self._height = height
        self._AgeDay = AgeDay
        self._stats = Plant._Stats()

    def show(self):
        print(f"{self._name}: {self._height}cm, {self._AgeDay} days old")
        self._stats.count_show()

    def grow(self):
        self._height += 8
        self._stats.count_grow()

    def get_stats(self) -> _Stats:
        return self._stats

    def age(self):
        self._AgeDay += 1
        self._stats.count_age()

    @classmethod
    def create_anonymous(cls) -> "Plant":
        return cls("Unknown plant", 0.0, 0)

    @staticmethod
    def CheckYear(day: int) -> bool:
        if day < 365:
            return False
        else:
            return True

    # Setteur
    def set_height(self, height: int):
        if height < 0:
            print(f"{self._name}: Error, height can't be negative")
            print("Height update rejected")
        else:
            self._height = height
            print(f"Height updated: {self._height}cm")

    def set_age(self, age: int):
        if age < 0:
            print(f"{self._name}: Error, age can't be negative")
            print("Age update rejected")
        else:
            self._AgeDay = age
            print(f"Height updated: {self._AgeDay} days")
    # Getteur

    def get_height(self):
        return self._height

    def get_age(self):
        return self._AgeDay

# Child Class


class Flower(Plant):
    _color: str
    _is_blooming: bool

    def __init__(self, name: str, height: float, AgeDay: int, color: str):
        super().__init__(name, height, AgeDay)
        self._color = color
        self._is_blooming = False

    def bloom(self):
        self._is_blooming = True

    def show(self):
        super().show()   # Calling parent method
        print(f" Color: {self._color}")
        if self._is_blooming:
            print(f" {self._name} is blooming beautifully!")
        else:
            print(f" {self._name} has not bloomed yet")


class Tree(Plant):
    _trunk_diameter: int
    _is_blooming: bool

    class _TreeStats(Plant._Stats):
        def __init__(self) -> None:
            super().__init__()
            self._shade_calls = 0

        def count_shade(self) -> None:
            self._shade_calls += 1

        def display(self) -> None:
            super().display()
            print(f" {self._shade_calls} shade")

    def __init__(self, name: str, height: float, AgeDay: int,
                 trunk_diameter: int):
        super().__init__(name, height, AgeDay)
        self._trunk_diameter = trunk_diameter
        self._stats = Tree._TreeStats()

    def produce_shade(self):
        print(
            f"Tree {self._name} now produces a shade of {self._height}."
            "0cm long and {self._trunk_diameter}.0cm wide."
            )
        self._stats.count_shade()

    def show(self):
        super().show()   # Calling parent method
        print(f" Trunk diameter: {self._trunk_diameter}cm")


class Vegetable(Plant):
    _season: str
    _nutrition: int

    def __init__(self, name: str, height: float, AgeDay: int, season: str):
        super().__init__(name, height, AgeDay)
        self._season = season
        self._nutrition = 0

    def bloom(self):
        print("[asking the rose to bloom]")
        self._is_blooming = True

    def show(self):
        super().show()   # Calling parent method
        print(f" Harvest season: {self._season}")
        print(f" Nutritional value: {self._nutrition}")

    def grow(self):
        super().grow()
        self._nutrition += 1


class Seed(Flower):
    _numberSeeds: int

    def __init__(self, name: str, height: float, AgeDay: int, color: str):
        super().__init__(name, height, AgeDay, color)
        self._numberSeeds = 0

    def bloom(self) -> None:
        super().bloom()
        self._numberSeeds = 42

    def show(self):
        super().show()   # Calling parent method
        print(f"Seeds: {self._numberSeeds}")


def display_stats(plant: Plant) -> None:
    print(f"[statistics for {plant._name}]")
    plant.get_stats().display()


if __name__ == "__main__":
    print("=== Garden statistics ===")
    print("=== Check year-old")
    print(f"Is 30 days more than a year? -> {Plant.CheckYear(30)}")
    print(f"Is 400 days more than a year? -> {Plant.CheckYear(400)}")

    print("\n=== Flower")
    Rose = Flower("Rose", 15, 10, "red")
    Rose.show()
    display_stats(Rose)
    print("[asking the rose to grow and bloom]")
    Rose.bloom()
    Rose.grow()
    Rose.show()
    display_stats(Rose)

    print("\n=== Tree")
    Oak = Tree("Oak", 200, 365, 5)
    Oak.show()
    display_stats(Oak)
    print("[asking the oak to produce shade]")
    Oak.produce_shade()
    display_stats(Oak)

    print("\n=== Seed")
    Sunflower = Seed("Sunflower", 80, 45, "yellow")
    Sunflower.show()
    print("[make sunflower grow, age and bloom]")
    for i in range(20):
        Sunflower.grow()
        Sunflower.age()
    Sunflower.bloom()
    Sunflower.show()
    display_stats(Sunflower)

    print("\n=== Anonymous")
    Anonymous = Plant.create_anonymous()
    Anonymous.show()
    display_stats(Anonymous)
