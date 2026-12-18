def garden_operations(operation_number: int) -> None:
    test1: str = "slt"
    test2: int = 5
    if operation_number == 0:
        nb1: int = int("abc")  # code qui lève une ValueError
    elif operation_number == 1:
        nb2: float = 5 / 0  # code qui lève une ZeroDivisionError
    elif operation_number == 2:
        nb3 = open("test.txt", "r")
    elif operation_number == 3:
        test1 = test1 + test2
    else:
        return


def test_error_types() -> None:
    for i in range(5):          # 0 à 4
        print(f"Testing operation {i}...")
        try:
            garden_operations(i)
            print("Operation completed successfully")
        except (ValueError, ZeroDivisionError, FileNotFoundError, TypeError) as e:
            print(f"Caught {e.__class__.__name__}: {e}")


if __name__ == "__main__":
    print("=== Garden Error Types Demo ===")
    test_error_types()
    print("\nAll error types tested successfully!")
