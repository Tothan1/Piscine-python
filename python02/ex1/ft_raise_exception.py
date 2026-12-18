
def input_temperature(temp_str: str) -> int:
    res: int

    res = int(temp_str)
    if res < 0:
        raise ValueError(f"{res}°C is too cold for plants (min 0°C)")
    if res > 40:
        raise ValueError(f"{res}°C is too hot for plants (max 40°C)")
    return res


def test_temperature() -> None:
    print("\nInput data is '25'")
    try:
        input_temperature('25')
        print(f"Temperature is now {input_temperature('25')}°C\n")
    except ValueError as e:
        print(f"Caught input_temperature error: {e}\n")

    print("Input data is 'abc'")
    try:
        input_temperature('abc')
        print(f"Temperature is now {input_temperature('abc')}°C\n")
    except ValueError as e:
        print(f"Caught input_temperature error: {e}\n")

    print("Input data is '100'")
    try:
        input_temperature('100')
        print(f"Temperature is now {input_temperature('100')}°C\n")
    except ValueError as e:
        print(f"Caught input_temperature error: {e}\n")
    print("Input data is '-50'")
    try:
        input_temperature('-50')
        print(f"Temperature is now {input_temperature('-50')}°C\n")
    except ValueError as e:
        print(f"Caught input_temperature error: {e}\n")


if __name__ == "__main__":
    print("=== Garden Temperature ===")
    test_temperature()
    print("All tests completed - program didn't crash!")
