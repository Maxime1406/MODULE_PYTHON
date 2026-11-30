#!/usr/bin/python3

def garden_operations(operation_number: int) -> None:
    if operation_number == 0:
        int("abc")
    elif operation_number == 1:
        _ = 10 / 0
    elif operation_number == 2:
        open("/non/existent/file")
    elif operation_number == 3:
        _ = "plant" + 5


def test_error_types(operation_number: int):
    try:
        garden_operations(operation_number)
        print("Operation completed successfully")
    except ValueError as val_err:
        print(f"Caught ValueError: {val_err}")
    except ZeroDivisionError as div_err:
        print(f"Caught ZeroDivisionError: {div_err}")
    except FileNotFoundError as file_err:
        print(f"Caught FileNotFoundError: {file_err}")
    except TypeError as type_err:
        print(f"Caught TypeError: {type_err}")


def main() -> None:
    i: int = 0
    while i < 5:
        print(f"Testing operation {i}...")
        test_error_types(i)
        i += 1


if __name__ == "__main__":
    print("=== Garden Error Types Demo ===")
    main()
    print()
    print("All error types tested successfully!")
