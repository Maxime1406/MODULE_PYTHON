#!/usr/bin/python3

class Plant:
    def __init__(self, name: str, height: float, days: int) -> None:
        self._name = name
        self._height = height
        self._days = days

    def __str__(self) -> str:
        return (
            f"{self._name}: "
            f"{round(self._height, 2)}cm, {self._days} days old"
        )

    def grow(self, growth: float) -> None:
        self._height = self._height + growth

    def age(self, days: int) -> None:
        self._days = self._days + days

    def show(self) -> None:
        print(self)

    def get_height(self) -> float:
        return self._height

    def get_age(self) -> int:
        return self._days

    def set_height(self, height: float) -> None:
        if height > 0:
            self._height = height
            print(f"Height updated: {self._height}cm")
        else:
            error_data(self, "height")

    def set_age(self, age: int) -> None:
        if age >= 0:
            self._days = age
            print(f"Age updated: {self._days} days")
        else:
            error_data(self, "age")


def error_data(plant: Plant, data: str) -> None:
    if data == "height":
        print(f"{plant._name}: Error, height can't be negative")
        print("Height update rejected")
    elif data == "age":
        print(f"{plant._name}: Error, age can't be negative")
        print("Age update rejected")


def main() -> None:
    rose: Plant = Plant("Rose", 15.0, 10)
    print(f"Plant created: {rose}")
    print()
    rose.set_height(25)
    rose.set_age(30)
    print()
    rose.set_height(-5)
    rose.set_age(-5)
    print()
    print(f"Current state: {rose}")


if __name__ == "__main__":
    print("=== Garden Security System ===")
    main()
