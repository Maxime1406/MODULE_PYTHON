#!/usr/bin/python3

class Plant:
    def __init__(self, name: str, height: float, days: int) -> None:
        self.name = name
        self.height = height
        self.days = days

    def __str__(self) -> str:
        return f"{self.name}: {round(self.height, 2)}cm, {self.days} days old"

    def grow(self, growth: float) -> None:
        self.height = self.height + growth

    def age(self, days: int) -> None:
        self.days = self.days + days

    def show(self) -> None:
        print(self)


def main() -> None:
    rose: Plant = Plant("Rose", 25.0, 30)
    rose.show()
    growth: float = 0.8
    total_growth: float = 0
    for i in range(7):
        print(f"=== Day {i + 1} ===")
        rose.grow(growth)
        rose.age(1)
        rose.show()
        total_growth += growth
    print(f"Growth this week: {round(total_growth, 2)}cm")


if __name__ == "__main__":
    print("=== Garden Plant Growth ===")
    main()
