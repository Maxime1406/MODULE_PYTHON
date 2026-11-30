#!/usr/bin/python3

class GardenError(Exception):
    def __init__(self, message: str = "Unknown garden error") -> None:
        self.message = message
        Exception.__init__(self, message)

    def __str__(self) -> str:
        return f"{self.message}"


class PlantError(GardenError):
    def __init__(self, message: str = "Unknown plant error") -> None:
        GardenError.__init__(self, message)


class WaterError(GardenError):
    def __init__(self, message: str = "Unknown water error") -> None:
        GardenError.__init__(self, message)


def check_plant(wilt: float) -> None:
    if wilt > 30.0:
        raise PlantError("The tomato plant is wilting!")
    print(f"Plant looks good (wilt level: {wilt}%)")


def check_water(water: float) -> None:
    if water < 15.0:
        raise WaterError("Not enough water in the tank!")
    print(f"The tank capacity is enough (tank capacity: {water}%)")


def test_plant_error() -> None:
    print("Testing PlantError...")
    try:
        check_plant(45.0)
    except PlantError as err:
        print(f"Caught PlantError: {err}")


def test_water_error() -> None:
    print("Testing WaterError...")
    try:
        check_water(7.2)
    except WaterError as err:
        print(f"Caught WaterError: {err}")


def test_all_garden_errors() -> None:
    print("Testing catching all garden errors...")
    try:
        check_plant(31.7)
    except GardenError as err:
        print(f"Caught GardenError: {err}")
    try:
        check_water(12.8)
    except GardenError as err:
        print(f"Caught GardenError: {err}")


def main() -> None:
    test_plant_error()
    print()
    test_water_error()
    print()
    test_all_garden_errors()


if __name__ == "__main__":
    print("=== Custom Garden Errors Demo ===")
    print()
    main()
    print()
    print("All custom error types work correctly!")
