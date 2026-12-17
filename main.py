import os

ENTRY = "[Name], [N] [leak] yesterday = $[loss]. [Peer] fixed it in [X] min — want how? / Priya, 14 abandoned carts yesterday = $612. Loop & Co fixed it in 10 min — want how?"


def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY)
    print(ENTRY)


if __name__ == "__main__":
    main()
