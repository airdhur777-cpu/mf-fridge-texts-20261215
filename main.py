import os

TEXT = "3am again and u've had my door open for 3 mins. either take the cheese u came for or admit u came to see me."


def write_entry():
    for directory in ("/output", "./output"):
        try:
            os.makedirs(directory, exist_ok=True)
            with open(os.path.join(directory, "entry.txt"), "w", encoding="utf-8") as f:
                f.write(TEXT)
            return
        except OSError:
            continue
    raise OSError("no writable output directory")


def main():
    assert 1 <= len(TEXT) <= 160
    write_entry()


if __name__ == "__main__":
    main()
