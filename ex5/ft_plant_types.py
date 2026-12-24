#!/usr/bin/env python3
# *************************************************************************** #
#                                                                             #
#                                                         :::      ::::::::   #
#   ft_plant_types.py                                   :+:      :+:    :+:   #
#                                                     +:+ +:+         +:+     #
#   By: ttezcan <ttezcan@student.42istanbul.com.tr> +#+  +:+       +#+        #
#                                                 +#+#+#+#+#+   +#+           #
#   Created: 2026/06/24 22:24:30 by ttezcan            #+#    #+#             #
#   Updated: 2026/06/24 22:28:48 by ttezcan           ###   ########.fr       #
#                                                                             #
# *************************************************************************** #


class Plant:
    def __init__(
        self, name: str, starting_height: float, starting_age: int
    ) -> None:
        self._name = name
        self._height = starting_height
        self._age = starting_age

    def show(self) -> None:
        print(f"{self._name.capitalize()}: ", end="")
        print(f"{self._height:.1f}cm, ", end="")
        print(f"{self._age} days old")

    def grow(self) -> None:
        self._height += 0.8

    def age(self) -> None:
        self._age += 1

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


class Flower(Plant):
    def __init__(
        self, name: str, starting_height: float, starting_age: int, color: str
    ):
        super().__init__(name, starting_height, starting_age)
        self.color = color
        self.is_bloom = False

    def bloom(self) -> None:
        self.is_bloom = True
        if self.is_bloom:
            print(f"[asking the {self._name} to bloom]")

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
        self.trunk_diameter = trunk_diameter
        self.is_produce_shade = False

    def produce_shade(self) -> None:
        self.is_produce_shade = True
        if self.is_produce_shade:
            print(f"[asking the {self._name} to produce shade]")
            print(
                f"Tree {self._name} now produce a shade of {self._height}"
                f" long and {self.trunk_diameter}cm wide"
            )

    def show(self) -> None:
        super().show()
        print(f"Trunk diameter: {self.trunk_diameter}")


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


def writer(flower: Flower, tree: Tree, vegetable: Vegetable) -> None:
    print("=== Garden Plant Types ===")
    print("=== Flower")
    flower.show()
    flower.bloom()
    flower.show()
    print()
    print("=== Tree")
    tree.show()
    tree.produce_shade()
    print()
    print("=== Vegetable")
    vegetable.show()
    days: int = 20
    i: int = 1
    print("[make tomato grow and age for 20 days]")
    while i <= days:
        vegetable.grow()
        vegetable.age()
        i += 1
    vegetable.show()


def main() -> None:
    flower = Flower(
        name="Rose", starting_height=15, starting_age=10, color="Red"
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
    writer(flower=flower, tree=tree, vegetable=vegetable)


if __name__ == "__main__":
    main()
