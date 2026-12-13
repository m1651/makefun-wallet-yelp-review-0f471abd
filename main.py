import os

LINE = (
    "★☆☆☆☆ Lovely man, terrible tenant: at 2:13 a.m. he paid $47 for a "
    "'smart' water bottle and renewed Calm, unopened since March. "
    "I hold his cards; he holds my last $3 hostage."
)


def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
