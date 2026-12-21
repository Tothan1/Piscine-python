import sys


class OccurenceKey(Exception):
    def __init__(self, obj: str):
        super().__init__(f"Redundant item '{obj}' - discarding!")


if len(sys.argv) == 1:
    print("Please enter argument!")
else:
    print("=== Inventory System Analysis ===")

    dict = {}
    for arg in sys.argv[1:]:
        if arg.find(':') == -1:
            print(f"Error - invalid parameter '{arg}'")
            continue
        result: list = arg.split(':')
        try:
            for key in dict.keys():
                if key == result[0]:
                    raise OccurenceKey(result[0])
            dict.update({result[0]: int(result[1])})
        except (OccurenceKey) as e:
            print(f"{e}")
        except ValueError as e:
            print(f"Quantity error for '{result[0]}': {e}")
    print(f"Got inventory: {dict}")
    ItemList = list(dict.keys())
    QuantityList = list(dict.values())
    print(f"Item List: {ItemList}")
    SumIt: int = sum(QuantityList)
    print(
        f"Total quantity of the {len(QuantityList)} "
        f"items: {SumIt}"
    )
    for iv in dict:
        print(f"Item {iv} represents {round(((dict[iv] / SumIt) * 100), 1)}%")
    most: list = [QuantityList[0], 0]
    least: list = [QuantityList[0], 0]
    it: int = 0
    for i in QuantityList:
        if most[0] < i:
            most[0] = i
            most[1] = it
        if least[0] > i:
            least[0] = i
            least[1] = it
        it += 1
    print(f"Item most abundant: {ItemList[most[1]]} with quantity {most[0]}")
    print(
        f"Item least abundant: {ItemList[least[1]]} with quantity {least[0]}")
    dict.update({'magic_item': 1})
    print(f"Updated inventory: {dict}")
