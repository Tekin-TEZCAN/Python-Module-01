#!/usr/bin/env python3
# *************************************************************************** #
#                                                                             #
#                                                         :::      ::::::::   #
#   ft_plant_growth.py                                  :+:      :+:    :+:   #
#                                                     +:+ +:+         +:+     #
#   By: ttezcan <ttezcan@student.42istanbul.com.tr> +#+  +:+       +#+        #
#                                                 +#+#+#+#+#+   +#+           #
#   Created: 2026/06/24 22:24:10 by ttezcan            #+#    #+#             #
#   Updated: 2026/06/24 22:24:17 by ttezcan           ###   ########.fr       #
#                                                                             #
# *************************************************************************** #


class Plant:
    def __init__(self, name: str, height: float, age: int) -> None:
        self.name = name
        self.height = height
        self._age = age

    def show(self) -> None:
        print(f"{self.name.capitalize()}: ", end="")
        print(f"{self.height:.1f}cm, ", end="")
        print(f"{self._age} days old")

    def grow(self) -> None:
        self.height += 0.8

    def age(self) -> None:
        self._age += 1


def ft_writer(plant: Plant) -> None:
    i: int = 1
    plant.show()
    initial_height: float = plant.height
    for i in range(1, 8):
        print(f"=== Day {i} ===")
        plant.grow()
        plant.age()
        plant.show()
    last_height: float = plant.height
    print(f"Growth this week: {(last_height - initial_height):.1f}cm")


def main() -> None:
    plant1 = Plant(name="Rose", height=25, age=30)
    print("=== Garden Plant Growth ===")
    ft_writer(plant=plant1)


if __name__ == "__main__":
    main()
