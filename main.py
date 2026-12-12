LINE = (
    "★★★★★ He has cried into my neck twice, shared 41 fries, and told me "
    "things his therapist charges $180 to hear. I would bury a small body."
)


def main():
    try:
        out = open("/output/entry.txt", "w", encoding="utf-8")
    except OSError:
        out = open("entry.txt", "w", encoding="utf-8")
    with out as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
