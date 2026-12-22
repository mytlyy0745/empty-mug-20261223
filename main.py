import os

TEXT = (
    "hey it's ur mug. 3pm, empty since lunch, even the plant got water. "
    "refill me or i start clinking SOS at ur coworker til she adopts me + her french press"
)


def main():
    assert 1 <= len(TEXT) <= 160, f"entry text length {len(TEXT)} outside 1-160"
    assert TEXT.strip(), "entry text must not be only whitespace"
    output_path = os.environ.get("OUTPUT_PATH", "/output/entry.txt")
    directory = os.path.dirname(output_path)
    if directory:
        os.makedirs(directory, exist_ok=True)
    # Write atomically via a temp file in the same directory, so a crash
    # mid-write can never leave a truncated entry.txt behind.
    tmp_path = output_path + ".tmp"
    with open(tmp_path, "w", encoding="utf-8") as f:
        f.write(TEXT)
    os.replace(tmp_path, output_path)


if __name__ == "__main__":
    main()
