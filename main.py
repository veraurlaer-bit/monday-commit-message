import os

LINE = "fix: remove the load-bearing comment that said 'do not remove, this is load-bearing'"


def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as fh:
        fh.write(LINE)


if __name__ == "__main__":
    main()
