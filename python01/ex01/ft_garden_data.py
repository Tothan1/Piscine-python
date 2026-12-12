class Plant:
    def __init__(self, name:str, height:float, AgeDay:int):
        self._name=name;
        self._height=height;
        self._AgeDay=AgeDay;
    def show(self):
        print(f"{self._name}: {self._height}cm, {self._AgeDay} days old")




# def ft_garden_intro(name: str, height: int, age: int) -> None:
#     print("=== Welcome to My Garden ===")
#     print(f"Plant: {name}")
#     print(f"Height: {height}cm")
#     print(f"Age: {age} days")
#     print("=== End of Program ===")


if __name__ == "__main__":
    print("=== Garden Plant Registry ===")
    Rose = Plant("Rose", 25, 30)
    Sunflower = Plant("Sunflower", 80, 45)
    Cactus = Plant("Cactus", 15, 120)
    Rose.show()
    Sunflower.show()
    Cactus.show()
