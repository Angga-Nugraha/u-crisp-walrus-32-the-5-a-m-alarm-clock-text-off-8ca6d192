ENTRY = "Good morning. I watched you sleep through two alarms, so I've told your coffee machine you're 'a changed person' now."


def main():
    assert 1 <= len(ENTRY) <= 140, "entry must be 1-140 chars"
    assert "\n" not in ENTRY and "\r" not in ENTRY, "entry must be a single line"
    assert ENTRY.strip(), "entry must not be only whitespace"
    assert ENTRY.endswith("."), "entry must end with a period"
    try:
        with open("/output/entry.txt", "w", encoding="utf-8") as f:
            f.write(ENTRY)
    except OSError:
        pass
    print(ENTRY)


if __name__ == "__main__":
    main()
