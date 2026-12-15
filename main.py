import os

# Missed 9 a.m. call excuse, first draft: ransomed keys, toast as currency.
ENTRY = "Sorry I missed the 9 a.m. call: my neighbor's dog locked me out in pajamas and ransomed my keys for toast."


def main():
    """Write the entry where the judge expects it."""
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY)
    print(ENTRY)


if __name__ == "__main__":
    main()
