class Plant:
    _name: str
    _height: float
    _AgeDay: int
    def __init__(self, name:str, height:float, AgeDay:int):
        self._name=name;
        self._height=height;
        self._AgeDay=AgeDay;
    def show(self):
        print(f"{self._name}: {self._height}cm, {self._AgeDay} days old")
    def grow(self):
        self._height+=0.8
    def age(self):
        self._AgeDay+=1





if __name__ == "__main__":
    print("=== Plant Factory Output ===")
    Rose = Plant("Rose", 25, 30)
    print("Created: ", end="")
    Rose.show()

    Oak = Plant("Oak", 200, 365)
    print("Created: ", end="")
    Oak.show()

    Cactus = Plant("Cactus", 5, 90)
    print("Created: ", end="")
    Cactus.show()

    Sunflower = Plant("Sunflower", 80, 45)
    print("Created: ", end="")
    Sunflower.show()

    Fern = Plant("Fern", 15, 120)
    print("Created: ", end="")
    Fern.show()