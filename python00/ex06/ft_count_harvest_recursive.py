

def ft_count_harvest_recursive():
    dayForHarvest = int(input("Days since last watering: "))
    def count_day(current):
        if(current>dayForHarvest):
            return
        print("Day ", current)
        count_day(current+1)
    count_day(1)
    print("Harvest time!")
