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




if __name__ == "__main__":
    print("=== Garden Security System ===")
    Rose = Plant("Rose", 15, 10)
    print("Plant Created: ", end="")
    Rose.show()
    Rose.set_height(25)
    Rose.set_age(30)

    Rose.set_height(-5)
    Rose.set_age(-7)


    print("Current state: ", end="")
    Rose.show()
