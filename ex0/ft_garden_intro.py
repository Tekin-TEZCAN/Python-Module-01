#!/usr/bin/env python3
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
