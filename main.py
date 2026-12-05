"""Write the make.fun bounty entry to /output/entry.txt."""

import os

ENTRY = "My Wi-Fi shows five bars in the bathroom and dies at my desk, 3 meters from the router. It isn't weak — it waits until I open a call, then leaves."


def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8", newline="") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
