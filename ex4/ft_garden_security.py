#!/usr/bin/env python3
# *************************************************************************** #
#                                                                             #
#                                                         :::      ::::::::   #
#   ft_garden_security.py                               :+:      :+:    :+:   #
#                                                     +:+ +:+         +:+     #
#   By: ttezcan <ttezcan@student.42istanbul.com.tr> +#+  +:+       +#+        #
#                                                 +#+#+#+#+#+   +#+           #
#   Created: 2026/06/24 22:24:25 by ttezcan            #+#    #+#             #
#   Updated: 2026/06/24 22:24:27 by ttezcan           ###   ########.fr       #
#                                                                             #
# *************************************************************************** #

class Plant:
    def __init__(self, name: str, starting_height: float,
                 starting_age: int) -> None:
        self.name = name
        self.height = starting_height
        self._age = starting_age

    def show(self) -> None:
        print(f"{self.name.capitalize()}: ", end="")
        print(f"{self.height:.1f}cm, ", end="")
        print(f"{self._age} days old")

    def grow(self) -> None:
        self.height += 0.8

    def age(self) -> None:
        self._age += 1

    def set_height(self, _height: float) -> None:
        if _height < 0:
            print(f"{self.name}: Error, height can't be negative")
            print("Height update rejected")
        else:
            self.height = _height
            print(f"Height updated: {self.height}cm")

    def set_age(self, new_age: int) -> None:
        if new_age < 0:
            print(f"{self.name}: Error, age can't be negative")
            print("Age update rejected")
        else:
            self._age = new_age
            print(f"Age updated: {self._age} days")

    def get_height(self) -> float:
        return self.height

    def get_age(self) -> int:
        return self._age


def main() -> None:
    plant = Plant(name="Rose", starting_height=15.0, starting_age=10)
    print("=== Garden Security System ===")
    print("Plant Created: ", end="")
    plant.show()
    print()
    plant.set_height(25)
    plant.set_age(30)
    print()
    plant.set_height(-1)
    plant.set_age(-1)
    print()
    print("Current state: ", end="")
    plant.show()


if __name__ == "__main__":
    main()
