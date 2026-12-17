from pathlib import Path


EXCUSE = "It works on my machine because I gave the test suite one green checkmark; it promoted itself to QA."
OUTPUT_PATH = Path("/output/entry.txt")


def encode_entry(line: str = EXCUSE) -> bytes:
    if len(line) > 280:
        raise ValueError("The excuse must be at most 280 characters")
    if any(character in "\r\n\v\f\x1c\x1d\x1e\x85\u2028\u2029" for character in line):
        raise ValueError("The excuse must contain exactly one line")
    return line.encode("utf-8") + b"\n"


def write_entry(path: Path = OUTPUT_PATH) -> None:
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_bytes(encode_entry())


if __name__ == "__main__":
    write_entry()
