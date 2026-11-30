#!/usr/bin/python3

import sys


def parse_score(argv: str) -> int:
    len_argv: int = len(argv)
    if len_argv == 0:
        raise ValueError("Empty input")
    digits: dict[str, int] = {
        "0": 0, "1": 1, "2": 2, "3": 3, "4": 4,
        "5": 5, "6": 6, "7": 7, "8": 8, "9": 9,
    }
    i: int = 0
    result: int = 0
    while i < len_argv:
        if argv[i] not in digits:
            raise ValueError("Invalid score")
        result = result * 10 + digits[argv[i]]
        i += 1
    return result


def main() -> None:
    i: int = 1
    scores: list[int] = []
    while i < len(sys.argv):
        try:
            scores += [parse_score(sys.argv[i])]
        except ValueError:
            print(f"Invalid parameter: {sys.argv[i]}")
        i += 1
    if len(scores) > 0:
        total_players: int = len(sys.argv) - 1
        total_score: int = sum(scores)
        print(f"Scores processed: {scores}")
        print(f"Total players: {total_players}")
        print(f"Total score: {total_score}")
        print(f"Average score: {total_score / total_players}")
        print(f"High score: {max(scores)}")
        print(f"High score: {min(scores)}")
        print(f"Score range: {max(scores) - min(scores)}")
    else:
        print(f"No scores provided. Usage: "
              f"python3 {sys.argv[0]} <score1> <score2> ...")


if __name__ == "__main__":
    print("=== Player Score Analytics ===")
    main()
