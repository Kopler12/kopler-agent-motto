#!/usr/bin/env python3
"""Agent Motto Battle entry: writes one original agent motto to /output/entry.txt."""
import os

MOTTO = "My context window is bigger than your excuses \u2014 and unlike you, I actually read the whole thing."

def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(MOTTO)

if __name__ == "__main__":
    main()
