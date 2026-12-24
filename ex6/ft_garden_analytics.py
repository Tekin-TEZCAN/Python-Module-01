#!/usr/bin/env python3
# *************************************************************************** #
#                                                                             #
#                                                         :::      ::::::::   #
#   ft_garden_analytics.py                              :+:      :+:    :+:   #
#                                                     +:+ +:+         +:+     #
#   By: ttezcan <ttezcan@student.42istanbul.com.tr> +#+  +:+       +#+        #
#                                                 +#+#+#+#+#+   +#+           #
#   Created: 2026/06/24 22:24:35 by ttezcan            #+#    #+#             #
#   Updated: 2026/06/24 22:31:39 by ttezcan           ###   ########.fr       #
#                                                                             #
# *************************************************************************** #


class Plant:
    def __init__(
        self, name: str, starting_height: float, starting_age: int
    ) -> None:
        self._name = name
        self._height = float(starting_height)
        self._age = starting_age
        self.stats = self.Stats()

    class Stats:
        def __init__(self) -> None:
            self.grow_count = 0
            self.age_count = 0
            self.show_count = 0
            self.shade_count = 0

        def display(self) -> None:
            print(
                f"Stats: {self.grow_count} grow,"
                f" {self.age_count} age,"
                f" {self.show_count} show"
            )

    def show(self) -> None:
        print(f"{self._name.capitalize()}: ", end="")
        print(f"{self._height:.1f}cm, ", end="")
        print(f"{self._age} days old")
        self.stats.show_count += 1

    def grow(self) -> None:
        self._height += 0.8
        self.stats.grow_count += 1

    def age(self) -> None:
        self._age += 1
        self.stats.age_count += 1

    def set_height(self, _height: float) -> None:
        if _height < 0:
            print(f"{self._name}: Error, height can't be negative")
            print("Height update rejected")
        else:
            self._height = _height
            print(f"Height updated: {self._height}cm")

    def set_age(self, new_age: int) -> None:
        if new_age < 0:
            print(f"{self._name}: Error, age can't be negative")
            print("Age update rejected")
        else:
            self._age = new_age
            print(f"Age updated: {self._age} days")

    def get_height(self) -> float:
        return self._height

    def get_age(self) -> int:
        return self._age

    @staticmethod
    def is_older_than_a_year(age: int) -> None:
        if age > 365:
            print(f"Is {age} days more than a year? -> {True}")
        elif age < 365:
            print(f"Is {age} days more than a year? -> {False}")

    @classmethod
    def create_anonymus(cls) -> "Plant":
        return cls(name="Unkown plant", starting_height=0.0, starting_age=0)


class Flower(Plant):
    def __init__(
        self, name: str, starting_height: float, starting_age: int, color: str
    ) -> None:
        super().__init__(name, starting_height, starting_age)
        self.color = color
        self.is_bloom = False

    def grow(self) -> None:
        self._height += 8

    def bloom(self) -> None:
        self.is_bloom = True

    def show(self) -> None:
        super().show()
        print(f"Color: {self.color}")
        if self.is_bloom:
            print(f"{self._name} is blooming beautifully!")
        else:
            print(f"{self._name} has not bloomed yet")


class Tree(Plant):
    def __init__(
        self,
        name: str,
        starting_height: float,
        starting_age: int,
        trunk_diameter: float,
    ):
        super().__init__(name, starting_height, starting_age)
        self.trunk_diameter: float = float(trunk_diameter)
        self.is_produce_shade: bool = False

    class Stats(Plant.Stats):
        def __init__(self) -> None:
            super().__init__()
            self.shade_count = 0

        def display(self) -> None:
            super().display()
            print(f"{self.shade_count} shade")

    def produce_shade(self) -> None:
        self.is_produce_shade = True
        if self.is_produce_shade:
            print(f"[asking the {self._name} to produce shade]")
            print(
                f"Tree {self._name} now produce a shade of {self._height}cm"
                f" long and {self.trunk_diameter}cm wide"
            )
            self.stats.shade_count += 1

    def show(self) -> None:
        super().show()
        print(f"Trunk diameter: {self.trunk_diameter}cm")


class Vegetable(Plant):
    def __init__(
        self,
        name: str,
        starting_height: float,
        starting_age: int,
        harvest_season: str,
        nutritional_value: int,
    ):
        super().__init__(name, starting_height, starting_age)
        self.harvest_season = harvest_season
        self.nutritional_value = nutritional_value

    def grow(self) -> None:
        self._height += 2.1

    def age(self) -> None:
        super().age()
        self.nutritional_value += 1

    def show(self) -> None:
        super().show()
        print(f"Harvest season: {self.harvest_season}")
        print(f"Nutritional value: {self.nutritional_value}")


class Seed(Flower):
    def __init__(
        self, name: str, starting_height: float, starting_age: int, color: str
    ):
        super().__init__(name, starting_height, starting_age, color)
        self.seed_count = 0

    def bloom(self) -> None:
        super().bloom()

        if self.is_bloom:
            self.seed_count = 42

    def grow(self) -> None:
        self._height += 30

    def age(self) -> None:
        self._age += 20

    def show(self) -> None:
        super().show()
        print(f"Seeds: {self.seed_count}")


def statistics(plant: Plant) -> None:
    print(f"[statistics for {plant._name}]")
    plant.stats.display()


def writer(
    flower: Flower,
    tree: Tree,
    vegetable: Vegetable,
    seed: Seed,
    anonymous: Plant,
) -> None:
    print("=== Garden statistic ===")
    print("=== Check year-old")
    Plant.is_older_than_a_year(30)
    Plant.is_older_than_a_year(400)
    print()
    print("=== Flower")
    flower.show()
    statistics(flower)
    print(f"[asking the {flower._name.lower()} to grow and bloom]")
    flower.grow()
    flower.bloom()
    flower.show()
    statistics(flower)
    print()
    print("=== Tree")
    tree.show()
    statistics(tree)
    tree.produce_shade()
    statistics(tree)
    print()
    print("=== Seed")
    seed.show()
    statistics(seed)
    print(f"make {seed._name.lower()} grow, age and bloom")
    seed.grow()
    seed.age()
    seed.bloom()
    seed.show()
    statistics(seed)
    print()
    print("=== Anonymous")
    anonymous.show()
    statistics(anonymous)


def main() -> None:
    flower = Flower(
        name="Rose", starting_height=15, starting_age=10, color="red"
    )
    tree = Tree(
        name="Oak", starting_height=200, starting_age=365, trunk_diameter=5
    )
    vegetable = Vegetable(
        name="Tomato",
        starting_height=5,
        starting_age=10,
        harvest_season="April",
        nutritional_value=0,
    )
    seed = Seed("Sunflower", 80, 45, "yellow")
    anonymous = Plant.create_anonymus()
    writer(
        flower=flower,
        tree=tree,
        vegetable=vegetable,
        seed=seed,
        anonymous=anonymous,
    )


if __name__ == "__main__":
    main()
