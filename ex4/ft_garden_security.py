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
        return f"{self.name}: {float(self._height)}cm, {self._age} days old"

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


def main():
    print("=== Garden Security System ===")
    plant = Plant("Rose", 15.0, 10)
    print(f"Plant created: {plant.show()}\n")
    plant.set_height(25)
    plant.set_age(30)
    print("")
    plant.set_height(-25)
    plant.set_age(-30)
    print("")
    print(f"Current state: {plant.show()}")


if __name__ == "__main__":
    main()
