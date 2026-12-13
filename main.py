import os

LINE = (
    "Sir, you moved the deadline to 9am and still want today's numbers in it — "
    "should I time-travel, or just make them up like last quarter's forecast?"
)


def main():
    try:
        os.makedirs("/output", exist_ok=True)
        with open("/output/entry.txt", "w", encoding="utf-8") as f:
            f.write(LINE + "\n")
    except OSError:
        with open("entry.txt", "w", encoding="utf-8") as f:
            f.write(LINE + "\n")
    print(len(LINE))


if __name__ == "__main__":
    main()
