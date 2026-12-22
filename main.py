import os

TEXT = (
    "hey it's ur mug. 3pm, empty since lunch, even the plant got water. "
    "refill me or i start clinking SOS at ur coworker til she adopts me + her french press"
)


def main():
    output_path = os.environ.get("OUTPUT_PATH", "/output/entry.txt")
    directory = os.path.dirname(output_path)
    if directory:
        os.makedirs(directory, exist_ok=True)
    with open(output_path, "w", encoding="utf-8") as f:
        f.write(TEXT)


if __name__ == "__main__":
    main()
