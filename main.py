#!/usr/bin/env python3
"""Writes one sharp, funny unpopular food opinion to /output/entry.txt."""

import os

LINE = "Mashed potatoes are baby food for adults who refuse to admit they never grew up."

def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE + "\n")

if __name__ == "__main__":
    main()
