class Plant():
    class Stats():
        def __init__(self) -> None:
            self._grow_calls = 0
            self._age_calls = 0
            self._show_calls = 0

        def record_grow(self) -> None:
            self._grow_calls += 1

        def record_age(self) -> None:
            self._age_calls += 1

        def record_show(self) -> None:
            self._show_calls += 1

        def display(self) -> None:
            print(
                f"Stats:  {self._grow_calls} grow, "
                f"{self._age_calls} age, "
                f"{self._show_calls} show"
            )

    def __init__(self, name: str, height: float, age: int) -> None:
        self._name = name
        self._height = height
        self._age = age
        self._stats = Plant.Stats()

    @staticmethod
    def is_older_than_year(age: int) -> bool:
        return age > 365

    @classmethod
    def anonymous(cls) -> "Plant":
        return cls("Unknown", 0.0, 0)

    def grow(self, growth_rate: float) -> None:
        self._height = round(self._height + growth_rate, 1)
        self._stats.record_grow()

    def age_one_day(self) -> None:
        self._age += 1
        self._stats.record_age()

    def show(self) -> None:
        print(f"{self._name}:  {self._height}cm, {self._age} days old")
        self._stats.record_show()
    
    def get_name(self) -> str:
        return self._name


class Flower(Plant):
    def __init__(self, name: str, height: float, age: int, color: str) -> None:
        super().__init__(name, height, age)
        self._color = color
        self._bloomed = False

    def bloom(self) -> None:
        self._bloomed = True

    def show(self) -> None:
        super().show()
        print(f"Color:  {self._color}")
        if self._bloomed:
            print(f"{self._name} is blooming beautifully!")
        else:
            print(f"{self._name} has not bloomed yet")


class Seed(Flower):
    def __init__(self, name: str, height: float,
                 age: int, color: str, num_seeds: int) -> None:
        super().__init__(name, height, age, color)
        self._num_seeds = num_seeds

    def show(self) -> None:
        super().show()
        if self._bloomed:
            print(f"Seeds:  {self._num_seeds}")
        else:
            print("Seeds:  0")


class Tree(Plant):
    class TreeStats(Plant.Stats):
        def __init__(self) -> None:
            super().__init__()
            self._shade_calls = 0

        def record_shade(self) -> None:
            self._shade_calls += 1

        def display(self) -> None:
            super().display()
            print(f"{self._shade_calls} shade")

    def __init__(self, name: str, height: float,
                 age: int, trunk_diameter: float) -> None:
        super().__init__(name, height, age)
        self._trunk_diameter = trunk_diameter
        self._stats: Tree.TreeStats = Tree.TreeStats()

    def produce_shade(self) -> None:
        print(
            f"Tree {self._name} now produces a shade of "
            f"{self._height}cm long and {self._trunk_diameter}cm wide."
        )
        self._stats.record_shade()

    def show(self) -> None:
        super().show()
        print(f"Trunk diameter:  {self._trunk_diameter}cm")


def display_stats(plant: Plant) -> None:
    print(f"[statistics for {plant._name}]")
    plant._stats.display()


if __name__ == "__main__":
    print("=== Garden statistics ===")

    print("=== Check year-old")
    print(f"Is 30 days more than a year?  -> {Plant.is_older_than_year(30)}")
    print(f"Is 400 days more than a year?  -> {Plant.is_older_than_year(400)}")

    print()
    print("=== Flower")
    flower = Flower("Rose", 15.0, 10, "red")
    flower.show()
    display_stats(flower)
    print(f"[asking the {flower.get_name()} to grow and bloom]")
    flower.grow(8.0)
    flower.bloom()
    flower.show()
    display_stats(flower)

    print()
    print("=== Tree")
    tree = Tree("Oak", 200.0, 365, 5.0)
    tree.show()
    display_stats(tree)
    print(f"[asking the {tree.get_name()} to produce shade]")
    tree.produce_shade()
    display_stats(tree)

    print()
    print("=== Seed")
    seed = Seed("Sunflower", 80.0, 45, "Yellow", 42)
    seed.show()
    display_stats(seed)
    print(f"[make {seed.get_name()} grow, age and bloom]")
    seed.grow(30.0)
    seed.age_one_day()
    seed.bloom()
    seed.show()
    display_stats(seed)

    print()
    print("=== Anonymous")
    anon = Plant.anonymous()
    anon.show()
    display_stats(anon)
