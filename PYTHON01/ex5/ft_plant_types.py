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


class Flower(Plant):
    def __init__(
        self,
        name: str,
        height: float,
        days: int,
        color: str
    ) -> None:
        super().__init__(name, height, days)
        self._color = color
        self._bloomed: bool = False

    def bloom(self) -> None:
        self._bloomed = True

    def show(self) -> None:
        super().show()
        print(f" Color: {self._color}")
        if self._bloomed is False:
            print(f" {self._name} has not bloomed yet")
        elif self._bloomed is True:
            print(f" {self._name} is blooming beautifully!")


class Tree(Plant):
    def __init__(
        self,
        name: str,
        height: float,
        days: int,
        trunk_diameter: float
    ) -> None:
        super().__init__(name, height, days)
        self._trunk_diameter = trunk_diameter

    def produce_shade(self) -> str:
        return (f"Tree {self._name} now produces a shade of "
                f"{self._height}cm long and {self._trunk_diameter}cm wide.")

    def show(self) -> None:
        super().show()
        print(f" Trunk diameter: {self._trunk_diameter}")


class Vegetable(Plant):
    def __init__(
        self,
        name: str,
        height: float,
        days: int,
        harvest_season: str,
        nutritional_value: int
    ) -> None:
        super().__init__(name, height, days)
        self._harvest_season = harvest_season
        self._nutritional_value = nutritional_value

    def age(self, days: int) -> None:
        super().age(days)
        self._nutritional_value = self._nutritional_value + days

    def show(self) -> None:
        super().show()
        print(f" Harvest season: {self._harvest_season}")
        print(f" Nutritional value: {self._nutritional_value}")


def error_data(plant: Plant, data: str) -> None:
    if data == "height":
        print(f"{plant._name}: Error, height can't be negative")
        print("Height update rejected")
    elif data == "age":
        print(f"{plant._name}: Error, age can't be negative")
        print("Age update rejected")


def main() -> None:
    print("=== Flower")
    rose: Flower = Flower("Rose", 15.0, 10, "red")
    rose.show()
    print("[asking the rose to bloom]")
    rose.bloom()
    rose.show()
    print()
    print("=== Tree")
    oak: Tree = Tree("Oak", 200.0, 365, 5.0)
    oak.show()
    print("[asking the oak to produce shade]")
    print(f"{oak.produce_shade()}")
    print()
    print("=== Vegetable")
    tomato: Vegetable = Vegetable("Tomato", 5.0, 10, "April", 0)
    tomato.show()
    print("[make tomato grow and age for 20 days]")
    for _ in range(20):
        tomato.grow(2.1)
        tomato.age(1)
    tomato.show()


if __name__ == "__main__":
    print("=== Garden Plant Types ===")
    main()
