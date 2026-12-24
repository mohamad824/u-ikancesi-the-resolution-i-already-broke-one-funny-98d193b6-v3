ENTRY = "My resolution: no phone in bed. It broke at 1:12am when I used the phone flashlight to find the charger behind the bed, then doomscrolled until 4:03am."

OUTPUT_PATH = "/output/entry.txt"


def write_entry():
    import os

    os.makedirs("/output", exist_ok=True)
    data = ENTRY.encode("utf-8")
    assert 140 <= len(data) <= 158, f"entry length {len(data)} out of 140-158 range"
    with open(OUTPUT_PATH, "wb") as fh:
        fh.write(data)
    print(f"wrote {OUTPUT_PATH} ({len(data)} bytes)")


if __name__ == "__main__":
    write_entry()
