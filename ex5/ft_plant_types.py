class Plant:
    def __init__(self, name, height, age):
        self.name = name
        self._height = 0.0
        self._age = 0
        if height < 0:
            print(f"{self.name}: Error, height can't be negative")
        else:
            self._height = float(height)
        if age < 0:
            print(f"{self.name}: Error, age can't be negative")
        else:
            self._age = age

    def show(self):
        return f"{self.name}: {round(self._height, 1)}cm, {self._age} days old"

    def grow(self):
        self._height += 2.1

    def age(self):
        self._age += 1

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


class Tree(Plant):
    def __init__(self, name, height, age, trunk_diameter):
        super().__init__(name, height, age)
        self.trunk_diameter = float(trunk_diameter)

    def show(self):
        plant_info = super().show()
        print(plant_info)
        print(f" Trunk diameter: {self.trunk_diameter}cm")

    def produce_shade(self):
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


def main():
    print("=== Garden Plant Types ===")
    print("=== Flower")
    flower = Flower("Rose", 15.0, 10, "red")
    flower.show()
    print("[asking the rose to bloom]")
    flower.bloom()
    flower.show()
    print("")
    print("=== Tree")
    tree = Tree("Oak", 200.0, 365, 5.0)
    tree.show()
    print("[asking the oak to produce shade]")
    tree.produce_shade()
    print("")
    print("=== Vegetable")
    vegetable = Vegetable("Tomato", 5.0, 10, "April", 0)
    vegetable.show()
    print("[make tomato grow and age for 20 days]")
    for i in range(20):
        vegetable.age()
        vegetable.grow()
        vegetable.nutritional_value += 1
    vegetable.show()


if __name__ == "__main__":
    main()
