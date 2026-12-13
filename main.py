import os

LINE = 'I gave "hello" and "world" separate feature flags in a 400-line config file, because a bare print felt unmaintainable.'

def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE)

if __name__ == "__main__":
    main()
