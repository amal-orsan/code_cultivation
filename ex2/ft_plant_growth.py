class Plant():
    def __init__(self, name: str, height: float, age: int) -> None:
        self.name = name
        self.height = height
        self.age = age

    def grow(self, growth_rate: float) -> None:
        self.height = round(self.height + growth_rate, 1)

    def age_every_one_day(self) -> None:
        self.age += 1

    def show(self) -> None:
        print(
            f"{self.name}:  {self.height}cm, {self.age} days old"
            )


if __name__ == "__main__":
    print("=== Garden Plant Growth ===")
    plant1 = Plant("Rose", 25.0, 30)
    plant1.show()

    for i in range(7):
        print(f"=== Day {i + 1} ===")
        plant1.grow(0.8)
        plant1.age_every_one_day()
        plant1.show()

    total_growth = round(0.8 * 7, 1)
    print(f"Growth this week:  {total_growth}cm")
