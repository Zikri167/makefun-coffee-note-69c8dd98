import os

NOTE = "Exceeds expectations: two drops left, pot technically 'not empty,' refill rate a perfect 0% this quarter. Bravo."


def main():
    try:
        os.makedirs("/output", exist_ok=True)
        path = "/output/entry.txt"
        with open(path, "w", encoding="utf-8") as f:
            f.write(NOTE + "\n")
    except OSError:
        os.makedirs("./output", exist_ok=True)
        path = "./output/entry.txt"
        with open(path, "w", encoding="utf-8") as f:
            f.write(NOTE + "\n")
    print(path)


if __name__ == "__main__":
    main()
