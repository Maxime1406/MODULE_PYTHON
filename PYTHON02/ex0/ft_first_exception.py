#!/usr/bin/python3

def input_temperature(temp_str: str) -> int:
    return int(temp_str)


def test_temperature(temp_str: str) -> None:
    print(f"Input data is '{temp_str}'")
    try:
        temp: int = input_temperature(temp_str)
        print(f"Temperature is now {temp}°C")
    except ValueError as err:
        print(f"Caught input_temperature error: {err}")
    print()


def main() -> None:
    test_temperature("25")
    test_temperature("abc")


if __name__ == "__main__":
    print("=== Garden Temperature ===\n")
    main()
    print("All tests completed - program didn't crash!")
