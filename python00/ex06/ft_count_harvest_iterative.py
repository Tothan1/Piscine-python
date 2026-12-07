def ft_count_harvest_iterative():
    dayForHarvest = int(input("Days since last watering: "))
    for i in range(dayForHarvest):
        print("Day ", i+1)
    print("Harvest time!")
