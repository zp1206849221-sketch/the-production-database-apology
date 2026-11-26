import os

LINE = "Sorry — you said 'drop it by Friday,' so I dropped the production database on Thursday; good news, I can reconstruct it all from memory, having seen it exactly once."


def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
