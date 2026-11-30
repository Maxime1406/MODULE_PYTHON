#!/usr/bin/python3

class Plant:
    def __init__(self, name: str, height: float, days: int) -> None:
        self.name = name
        self.height = height
        self.days = days

    def __str__(self) -> str:
        return (
            f"Created: {self.name}: "
            f"{round(self.height, 2)}cm, {self.days} days old"
        )

    def grow(self, growth: float) -> None:
        self.height = self.height + growth

    def age(self, days: int) -> None:
        self.days = self.days + days

    def show(self) -> None:
        print(self)


def main() -> None:
    rose: Plant = Plant("Rose", 25.0, 30)
    oak: Plant = Plant("Oak", 200.0, 365)
    cactus: Plant = Plant("Cactus", 5.0, 90)
    sunflower: Plant = Plant("Sunflower", 80.0, 45)
    fern: Plant = Plant("Fern", 15.0, 120)
    rose.show()
    oak.show()
    cactus.show()
    sunflower.show()
    fern.show()


if __name__ == "__main__":
    print("=== Plant Factory Output ===")
    main()
