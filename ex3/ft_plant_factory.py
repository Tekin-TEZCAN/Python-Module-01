#!/usr/bin/env python3
# *************************************************************************** #
#                                                                             #
#                                                         :::      ::::::::   #
#   ft_plant_factory.py                                 :+:      :+:    :+:   #
#                                                     +:+ +:+         +:+     #
#   By: ttezcan <ttezcan@student.42istanbul.com.tr> +#+  +:+       +#+        #
#                                                 +#+#+#+#+#+   +#+           #
#   Created: 2026/06/24 22:24:20 by ttezcan            #+#    #+#             #
#   Updated: 2026/06/24 22:24:24 by ttezcan           ###   ########.fr       #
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


def ft_writer(plant: Plant) -> None:
    print("Created: ", end="")
    plant.show()


def main() -> None:
    plant1 = Plant(name="Rose", starting_height=25.0, starting_age=30)
    plant2 = Plant(name="Oak", starting_height=200.0, starting_age=365)
    plant3 = Plant(name="Cactus", starting_height=5.0, starting_age=90)
    plant4 = Plant(name="Sunflower", starting_height=80.0, starting_age=45)
    plant5 = Plant(name="Fern", starting_height=15.0, starting_age=120)
    print("=== Plant Factory Output ===")
    ft_writer(plant=plant1)
    ft_writer(plant=plant2)
    ft_writer(plant=plant3)
    ft_writer(plant=plant4)
    ft_writer(plant=plant5)


if __name__ == "__main__":
    main()
