class Plant:
    class Stats:
        def __init__(self):
            self.grow_calls = 0
            self.age_calls = 0
            self.show_calls = 0

        def display(self):
            print(
                f"Stats: {self.grow_calls} grow, "
                f"{self.age_calls} age, {self.show_calls} show"
            )

    def __init__(self, name, height, age):
        self.name = name
        self._height = 0.0
        self._age = 0
        self._stats = Plant.Stats()
        if height < 0:
            print(f"{self.name}: Error, height can't be negative")
        else:
            self._height = float(height)
        if age < 0:
            print(f"{self.name}: Error, age can't be negative")
        else:
            self._age = age

    def show(self):
        self._stats.show_calls += 1
        return f"{self.name}: {round(self._height, 1)}cm, {self._age} days old"

    def grow(self):
        self._height += 8.0
        self._stats.grow_calls += 1

    def age(self):
        self._age += 20
        self._stats.age_calls += 1

    def set_height(self, new_height):
        if new_height < 0:
            print(f"{self.name}: Error, height can't be negative")
            print("Height update rejected")
        else:
            self._height = new_height
            print(f"Height updated: {self._height}cm")

    def set_age(self, new_age):
        if new_age < 0:
            print(f"{self.name}: Error, age can't be negative")
            print("Age update rejected")
        else:
            self._age = new_age
            print(f"Age updated: {self._age} days")

    def get_height(self):
        return self._height

    def get_age(self):
        return self._age

    @staticmethod
    def year_check(age):
        print(f"Is {age} days more than a year? -> {age > 365}")

    @classmethod
    def unknown_plant(cls):
        return cls("Unknown plant", 0.0, 0)


class Flower(Plant):
    def __init__(self, name, height, age, color):
        super().__init__(name, height, age)
        self.color = color
        self.bloomed = False

    def show(self):
        plant_info = super().show()
        print(plant_info)
        print(f" Color: {self.color}")
        if self.bloomed:
            print(f" {self.name} is blooming beautifully!")
        else:
            print(f" {self.name} has not bloomed yet")

    def bloom(self):
        self.bloomed = True


class Seed(Flower):
    def __init__(self, name, height, age, color):
        super().__init__(name, height, age, color)
        self.seeds = 0

    def bloom(self):
        super().bloom()
        self.seeds = 42

    def show(self):
        super().show()
        print(f" Seeds: {self.seeds}")


class Tree(Plant):
    def __init__(self, name, height, age, trunk_diameter):
        super().__init__(name, height, age)
        self.trunk_diameter = float(trunk_diameter)
        self._shade_calls = 0

    def show(self):
        plant_info = super().show()
        print(plant_info)
        print(f" Trunk diameter: {self.trunk_diameter}cm")

    def produce_shade(self):
        self._shade_calls += 1
        shade = f"{self._height}cm long and {self.trunk_diameter}cm wide."
        print(f"Tree {self.name} now produces a shade of {shade}")


class Vegetable(Plant):
    def __init__(self, name, height, age, harvest_season, nutritional_value):
        super().__init__(name, height, age)
        self.harvest_season = harvest_season
        self.nutritional_value = nutritional_value

    def show(self):
        plant_info = super().show()
        print(plant_info)
        print(f" Harvest season: {self.harvest_season}")
        print(f" Nutritional value: {self.nutritional_value}")


def display_stats(plant):
    print(f"[statistics for {plant.name}]")
    plant._stats.display()
    if plant.__class__ == Tree:
        print(f" {plant._shade_calls} shade")


def main():
    print("=== Garden statistics ===")
    print("=== Check year-old")
    plant = Plant("Fern", 20.0, 30)
    plant2 = Plant("Fern", 100.0, 400)
    Plant.year_check(plant.get_age())
    Plant.year_check(plant2.get_age())

    print("\n=== Flower")
    flower = Flower("Rose", 15.0, 10, "red")
    flower.show()
    display_stats(flower)
    print("[asking the rose to grow and bloom]")
    flower.grow()
    flower.bloom()
    flower.show()
    display_stats(flower)

    print("\n=== Tree")
    tree = Tree("Oak", 200.0, 365, 5.0)
    tree.show()
    display_stats(tree)
    print("[asking the oak to produce shade]")
    tree.produce_shade()
    display_stats(tree)

    print("\n=== Seed")
    sunflower = Seed("Sunflower", 80.0, 45, "yellow")
    sunflower.show()
    print("[make sunflower grow, age and bloom]")
    sunflower.age()
    sunflower.set_height(110.0)
    sunflower.bloom()
    sunflower.show()
    display_stats(sunflower)

    print("\n=== Anonymous")
    unknown = Plant.unknown_plant()
    print(unknown.show())
    display_stats(unknown)


if __name__ == "__main__":
    main()
