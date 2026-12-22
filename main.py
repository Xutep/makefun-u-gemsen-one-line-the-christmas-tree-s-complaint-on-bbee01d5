import os

LINE = (
    "It's 6 a.m., kids: since December 1st I've held your crooked star, "
    "47 ornaments and the cat on half a bowl of water \u2014 refill me "
    "before I become the fire hazard you insured."
)


def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE + "\n")


if __name__ == "__main__":
    main()
