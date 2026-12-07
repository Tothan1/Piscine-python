def ft_seed_inventory(seed_type: str, quantity: int, unit: str) -> None:
    seed_type = seed_type.capitalize()
    if unit == "packets" or unit == "grams":
        str_quantity:str = str(quantity)+" "+ unit
        if unit == "packets":
            str_quantity= str_quantity +" available"
        else:
            str_quantity= str_quantity +" total"
    elif unit == "area":
        str_quantity = "covers " + str(quantity) + " square meters"
    else:
        str_quantity = str(quantity) + " Unknown unit type"
    print(seed_type,"seeds:", str_quantity)
