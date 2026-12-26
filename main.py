import os

ENTRY = "Whip 1c Greek yogurt + 2 tbsp peanut butter, honey, cinnamon & salt; top microwaved ripe banana, peanuts & chocolate chips—cold, creamy, salty-sweet, crunchy, 30g protein, 3 min."


def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
