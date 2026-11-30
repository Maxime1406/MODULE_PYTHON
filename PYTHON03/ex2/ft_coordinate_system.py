#!/usr/bin/python3

import math


def atof(coord: str) -> float:
    i: int = 0
    sign: float = 1.0
    int_res: float = 0.0
    frac_res: float = 0.0
    scale: float = 0.1
    has_dot: bool = False
    has_digit: bool = False
    digits: dict[str, float] = {
        "0": 0.0, "1": 1.0, "2": 2.0, "3": 3.0, "4": 4.0,
        "5": 5.0, "6": 6.0, "7": 7.0, "8": 8.0, "9": 9.0,
    }
    try:
        while coord[i] == " ":
            i += 1
        if coord[i] == "-" or coord[i] == "+":
            if coord[i] == "-":
                sign = -sign
            i += 1

        while True:
            ch: str = coord[i]
            if ch == " ":
                while coord[i] == " ":
                    i += 1
                raise ValueError(
                    f"Error on parameter '{coord}': "
                    f"could not convert string to float: '{coord}'"
                )
            if ch == ".":
                if has_dot:
                    raise ValueError(
                        f"Error on parameter '{coord}': "
                        f"could not convert string to float: '{coord}'"
                    )
                has_dot = True
            elif ch in digits:
                has_digit = True
                if not has_dot:
                    int_res = int_res * 10.0 + digits[ch]
                else:
                    frac_res += digits[ch] * scale
                    scale *= 0.1
            else:
                raise ValueError(
                    f"Error on parameter '{coord}': "
                    f"could not convert string to float: '{coord}'"
                )
            i += 1
    except IndexError:
        pass

    if not has_digit:
        raise ValueError(
            f"Error on parameter '{coord}': "
            f"could not convert string to float: '{coord}'"
        )
    return sign * (int_res + frac_res)


def parse_input(coord: str) -> tuple[float, float, float]:
    i: int = 0
    commas: int = 0
    parts: list[str] = ["", "", ""]
    try:
        while True:
            ch: str = coord[i]
            if ch == ",":
                commas += 1
            elif commas <= 2:
                parts[commas] += ch
            i += 1
    except IndexError:
        pass
    if commas != 2 or parts[0] == "" or parts[1] == "" or parts[2] == "":
        raise SyntaxError("Invalid syntax")
    return (atof(parts[0]), atof(parts[1]), atof(parts[2]))


def get_player_pos() -> tuple[float, float, float]:
    while True:
        coord: str = input("Enter new coordinates "
                           "as floats in format 'x,y,z': ")
        try:
            x, y, z = parse_input(coord)
            position: tuple[float, float, float] = (x, y, z)
            return position
        except SyntaxError:
            print("Invalid syntax")
        except ValueError as err:
            print(f"{err}")


def main() -> None:
    print("Get a first set of coordinates")
    pos1: tuple[float, float, float] = get_player_pos()
    x1, y1, z1 = pos1
    print(f"Got a first tuple: {pos1}")
    print(f"It includes: X={x1}, Y={y1}, Z={z1}")
    center_distance: float = math.sqrt(
        (0.0 - x1) ** 2 + (0.0 - y1) ** 2 + (0.0 - z1) ** 2
    )
    print(f"Distance to center: {round(center_distance, 4)}")
    print("Get a second set of coordinates")
    pos2: tuple[float, float, float] = get_player_pos()
    x2, y2, z2 = pos2
    points_distance: float = math.sqrt(
        (x2 - x1) ** 2 + (y2 - y1) ** 2 + (z2 - z1) ** 2
    )
    print(f"Distance between the 2 sets of coordinates: "
          f"{round(points_distance, 4)}")


if __name__ == "__main__":
    print("=== Game Coordinate System ===\n")
    main()
