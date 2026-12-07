def ft_plant_age():
    ageofPlant = int(input("Enter plant age in days: "))
    if ageofPlant > 60:
        print("Plant is ready to harvest!")
    else:
        print("Plant needs more time to grow.")
