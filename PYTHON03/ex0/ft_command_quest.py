#!/usr/bin/python3

import sys


def main() -> None:
    total_arguments: int = len(sys.argv)
    print(f"Program name: {sys.argv[0]}")
    if total_arguments > 1:
        print(f"Arguments received: {total_arguments - 1}")
        i: int = 1
        while i < total_arguments:
            print(f"Argument {i}: {sys.argv[i]}")
            i += 1
    else:
        print("No arguments provided!")
    print(f"Total arguments: {total_arguments}")


if __name__ == "__main__":
    print("=== Command Quest ===")
    main()
