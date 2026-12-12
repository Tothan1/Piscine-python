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

    #Setteur
    def set_height(self, height:int):
        if height<0:
            print(f"{self._name}: Error, height can't be negative")
            print("Height update rejected")
        else:
            self._height=height
            print(f"Height updated: {self._height}cm")
    def set_age(self, age:int):
            if age<0:
                print(f"{self._name}: Error, age can't be negative")
                print("Age update rejected")
            else:
                self._AgeDay=age
                print(f"Height updated: {self._AgeDay} days")
    #Getteur
    def get_height(self):
        return self._height
    def get_age(self):
        return self._AgeDay

#Child Class
class Flower(Plant):
    _color:str
    _is_blooming: bool
    def __init__(self, name:str, height:float, AgeDay:int, color:str):
        super().__init__(name, height, AgeDay)
        self._color=color
        self._is_blooming=False
    def bloom(self):
        self._is_blooming=True
    def show(self):
        super().show()   # Calling parent method
        print(f" Color: {self._color}")
        if self._is_blooming:
            print(f" {self._name} is blooming beautifully!")
        else:
            print(f" {self._name} has not bloomed yet")

class Tree(Plant):
    _trunk_diameter:int
    _is_blooming: bool
    def __init__(self, name:str, height:float, AgeDay:int, trunk_diameter:int):
        super().__init__(name, height, AgeDay)
        self._trunk_diameter=trunk_diameter
    def produce_shade(self):
        print(f"Tree {self._name} now produces a shade of {self._height}.0cm long and {self._trunk_diameter}.0cm wide.")
    def show(self):
        super().show()   # Calling parent method
        print(f" Trunk diameter: {self._trunk_diameter}cm")

class Vegetable(Plant):
    _season:str
    _nutrition: int
    def __init__(self, name:str, height:float, AgeDay:int, season:str):
        super().__init__(name, height, AgeDay)
        self._season=season
        self._nutrition=0
    def bloom(self):
        print("[asking the rose to bloom]")
        self._is_blooming=True
    def show(self):
        super().show()   # Calling parent method
        print(f" Harvest season: {self._season}")
        print(f" Nutritional value: {self._nutrition}")
    def grow(self):
        super().grow()
        self._nutrition+=1





if __name__ == "__main__":
    print("=== Garden Plant Types ===")
    print("=== Flower")
    Rose = Flower("Rose", 15, 10, "red")
    Rose.show()
    Rose.bloom()
    print("[asking the rose to bloom]")
    Rose.show()

    print("\n=== Tree")
    Oak = Tree("Oak", 200, 365, 5)
    Oak.show()
    print("[asking the oak to produce shade]")
    Oak.produce_shade()

    print("\n=== Vegetable")
    Tomato = Vegetable("Tomato", 5, 10, "April")
    Tomato.show()
    print("[make tomato grow and age for 20 days]")
    for i in range(20):
        Tomato.grow()
        Tomato.age()
    Tomato.show()
