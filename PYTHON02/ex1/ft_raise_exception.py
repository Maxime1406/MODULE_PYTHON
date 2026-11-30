#!/usr/bin/python3

def input_temperature(temp_str: str) -> int:
    temp: int = int(temp_str)
    if temp < 0:
        raise ValueError(f"{temp}°C is too cold for plants (min 0°C)")
    elif temp > 40:
        raise ValueError(f"{temp}°C is too hot for plants (max 40°C)")
    return temp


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
    test_temperature("100")
    test_temperature("-50")


if __name__ == "__main__":
    print("=== Garden Temperature Checker ===\n")
    main()
    print("All tests completed - program didn't crash!")
