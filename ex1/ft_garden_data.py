#!/usr/bin/env python3
# *************************************************************************** #
#                                                                             #
#                                                         :::      ::::::::   #
#   ft_garden_data.py                                   :+:      :+:    :+:   #
#                                                     +:+ +:+         +:+     #
#   By: ttezcan <ttezcan@student.42istanbul.com.tr> +#+  +:+       +#+        #
#                                                 +#+#+#+#+#+   +#+           #
#   Created: 2026/06/24 22:24:04 by ttezcan            #+#    #+#             #
#   Updated: 2026/06/24 22:24:09 by ttezcan           ###   ########.fr       #
#                                                                             #
# *************************************************************************** #


class Plant:
    def __init__(self, name: str, height: int, age: int) -> None:
        self.name = name
        self.height = height
        self.age = age

    def show(self) -> None:
        print(f"{self.name.capitalize()}: ", end="")
        print(f"{self.height}cm, ", end="")
        print(f"{self.age} days old")


def main() -> None:
    plant1 = Plant(name="Rose", height=25, age=30)
    plant2 = Plant(name="Sunflower", height=80, age=45)
    plant3 = Plant(name="Cactus", height=15, age=120)
    print("=== Garden Plant Registry ===")
    plant1.show()
    plant2.show()
    plant3.show()


if __name__ == "__main__":
    main()
