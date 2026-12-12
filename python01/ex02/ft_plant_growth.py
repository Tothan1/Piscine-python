class Plant:
    _name: str
    _height: float
    _AgeDay: int
    _evolutionHeight: float

    def __init__(self, name: str, height: float, AgeDay: int):
        self._evolutionHeight = 0
        self._name = name
        self._height = height
        self._AgeDay = AgeDay

    def show(self):
        print(f"{self._name}: {self._height + self._evolutionHeight}cm, "
              f"{self._AgeDay} days old"
              )

    def grow(self):
        self._evolutionHeight += 0.8

    def age(self):
        self._AgeDay += 1


if __name__ == "__main__":
    print("=== Garden Plant Growth ===")
    Rose = Plant("Rose", 25, 30)
    Rose.show()
    for i in range(7):
        print(f"=== Day {i + 1} ===")
        Rose.grow()
        Rose.age()
        Rose.show()
    print(f"Growth this week: {Rose._evolutionHeight}cm")
