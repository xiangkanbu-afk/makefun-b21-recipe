import os

ENTRY = "Pan-sear chicken thighs in brown butter with smashed garlic, rest 5 minutes, then finish with lemon zest and flaky salt — bistro-golden, juicy, and bright."


def main() -> None:
    text = ENTRY.strip()
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(text)


if __name__ == "__main__":
    main()
