#!/usr/bin/python3


class Plant:
    def __init__(self, name: str, height: float, days: int) -> None:
        self._name = name
        self._height = height
        self._days = days
        self._stats = self.Stats()

    class Stats:
        def __init__(self) -> None:
            self._grow_count: int = 0
            self._age_count: int = 0
            self._show_count: int = 0

        def number_grow(self) -> None:
            self._grow_count += 1

        def number_age(self) -> None:
            self._age_count += 1

        def number_show(self) -> None:
            self._show_count += 1

        def __str__(self) -> str:
            return (
                f"Stats: {self._grow_count} grow, {self._age_count} age, "
                f"{self._show_count} show"
            )

    def show_stats(self) -> None:
        print(f"{self._stats}")

    def __str__(self) -> str:
        return (
            f"{self._name}: "
            f"{round(self._height, 2)}cm, {self._days} days old"
        )

    def grow(self, growth: float) -> None:
        self._height = self._height + growth
        self._stats.number_grow()

    def age(self, days: int) -> None:
        self._days = self._days + days
        self._stats.number_age()

    def show(self) -> None:
        print(self)
        self._stats.number_show()

    @classmethod
    def anonymous(cls) -> "Plant":
        return cls("Unknown plant", 0.0, 0)

    @staticmethod
    def error_data(plant: "Plant", data: str) -> None:
        if data == "height":
            print(f"{plant._name}: Error, height can't be negative")
            print("Height update rejected")
        elif data == "age":
            print(f"{plant._name}: Error, age can't be negative")
            print("Age update rejected")

    @staticmethod
    def older(age: int) -> bool:
        if age > 365:
            return True
        else:
            return False

    def get_height(self) -> float:
        return self._height

    def get_age(self) -> int:
        return self._days

    def set_height(self, height: float) -> None:
        if height > 0:
            self._height = height
            print(f"Height updated: {self._height}cm")
        else:
            self.error_data(self, "height")

    def set_age(self, age: int) -> None:
        if age >= 0:
            self._days = age
            print(f"Age updated: {self._days} days")
        else:
            self.error_data(self, "age")


class Flower(Plant):
    def __init__(
        self,
        name: str,
        height: float,
        days: int,
        color: str,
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
        self._shade_count: int = 0

    def produce_shade(self) -> None:
        self._shade_count += 1
        print(f"Tree {self._name} now produces a shade of "
              f"{self._height}cm long and {self._trunk_diameter}cm wide.")

    def show(self) -> None:
        super().show()
        print(f" Trunk diameter: {self._trunk_diameter}cm")

    def show_stats(self) -> None:
        super().show_stats()
        print(f" {self._shade_count} shade")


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


class Seed(Flower):
    def __init__(
        self,
        name: str,
        height: float,
        days: int,
        color: str,
        nb_seeds: int,
    ) -> None:
        super().__init__(name, height, days, color)
        self._nb_seeds = nb_seeds

    def bloom(self) -> None:
        super().bloom()
        self._nb_seeds = 42

    def show(self) -> None:
        super().show()
        print(f" Seeds: {self._nb_seeds}")


def display_stats(plant: Plant) -> None:
    print(f"[statistics for {plant._name}]")
    plant.show_stats()


def main() -> None:
    print("=== Check year-old")
    print(f"Is 30 days more than a year? -> {Plant.older(30)}")
    print(f"Is 400 days more than a year? -> {Plant.older(400)}\n")
    print("=== Flower")
    rose: Flower = Flower("Rose", 15.0, 10, "red")
    rose.show()
    display_stats(rose)
    print("[asking the rose to grow and bloom]")
    rose.grow(8)
    rose.bloom()
    rose.show()
    display_stats(rose)
    print()
    print("=== Tree")
    oak: Tree = Tree("Oak", 200.0, 365, 5.0)
    oak.show()
    display_stats(oak)
    print("[asking the oak to produce shade]")
    oak.produce_shade()
    display_stats(oak)
    print()
    print("=== Seed")
    sunflower: Seed = Seed("Sunflower", 80.0, 45, "yellow", 0)
    sunflower.show()
    print("[make sunflower grow, age and bloom]")
    sunflower.grow(30)
    sunflower.age(20)
    sunflower.bloom()
    sunflower.show()
    display_stats(sunflower)
    print()
    print("=== Anonymous")
    anonymous: Plant = Plant.anonymous()
    anonymous.show()
    display_stats(anonymous)


if __name__ == "__main__":
    print("=== Garden statistics ===")
    main()
