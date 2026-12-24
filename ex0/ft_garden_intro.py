#!/usr/bin/env python3
# *************************************************************************** #
#                                                                             #
#                                                         :::      ::::::::   #
#   ft_garden_intro.py                                  :+:      :+:    :+:   #
#                                                     +:+ +:+         +:+     #
#   By: ttezcan <ttezcan@student.42istanbul.com.tr> +#+  +:+       +#+        #
#                                                 +#+#+#+#+#+   +#+           #
#   Created: 2026/06/24 22:24:00 by ttezcan            #+#    #+#             #
#   Updated: 2026/06/24 22:24:01 by ttezcan           ###   ########.fr       #
#                                                                             #
# *************************************************************************** #


def ft_writer(name: str, height: int, age: int) -> None:
    print("=== Welcome to My Garden ===")
    print(f"Plant: {name}")
    print(f"Height: {height}cm")
    print(f"Age: {age} days")
    print()
    print("=== End of Program ===")


def ft_garden_intro() -> None:
    name: str = "Rose"
    height: int = 25
    age: int = 30
    ft_writer(name=name, height=height, age=age)


def main() -> None:
    ft_garden_intro()


if __name__ == "__main__":
    main()
