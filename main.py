#!/usr/bin/env python3
"""Run the student score statistics demo."""

from utils import calculate_statistics


DEFAULT_SCORES = [88, 76, 95, 61, 83]


def main():
    stats = calculate_statistics(DEFAULT_SCORES)

    print("Student Score Statistics")
    print("Version: 1.1")
    print("Scores:", ", ".join(str(score) for score in DEFAULT_SCORES))
    print("Count: {count}".format(**stats))
    print("Average: {average:.2f}".format(**stats))
    print("Highest: {highest}".format(**stats))
    print("Lowest: {lowest}".format(**stats))


if __name__ == "__main__":
    main()
