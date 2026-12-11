import os

LINE = (
    "Only my laptop had DEBUG=1; at 2:47 Maya screenshotted "
    "prod serving my 'cleared' cache—delete it."
)


def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
