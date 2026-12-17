import os

LINE = "Fine, I confess: I die mid-movie because you named me 'PrettyFlyForAWiFi' in 2016, never thanked me, and blame me for the buffering."

def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE + "\n")
    print(LINE)


if __name__ == "__main__":
    main()
