import os

LINE = (
    "HI HONEY, ITS MOM TESTING TEXTING. DO NOT REPLY. "
    "OK NOW REPLY SO I KNOW IT WORKED. WHY ARENT YOU REPLYING?? CALL ME."
)


def main() -> None:
    assert 1 <= len(LINE) <= 120
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE)
    print(LINE)


if __name__ == "__main__":
    main()
