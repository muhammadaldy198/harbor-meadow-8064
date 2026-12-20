# SPDX-License-Identifier: MIT
import os

TEXT = (
    "vet said i'm 4 kilos overweight. i told him you eat my chicken. "
    "he has prescribed you a walk"
)


def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(TEXT + "\n")


if __name__ == "__main__":
    main()
