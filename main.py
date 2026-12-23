import os
import re

findall = re.findall
token_pattern = rb"[a-z]\d+"


def decode(data):
    tokens = findall(token_pattern, data)
    if len(data) > 32768:
        table = {
            bytes((letter,)) + str(count).encode(): bytes((letter,)) * count
            for letter in range(97, 123)
            for count in range(1, 100)
        }
        lookup = table.get
        parts = [lookup(token) or token[:1] * int(token[1:]) for token in tokens]
    else:
        parts = [token[:1] * int(token[1:]) for token in tokens]
    return b"".join(parts) + b"\n"


def main():
    input_dir = os.environ.get("MAKEFUN_INPUT_DIR", "/input")
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    name = os.listdir(input_dir)[0]
    with open(os.path.join(input_dir, name), "rb") as source:
        data = source.read()
    os.makedirs(output_dir, exist_ok=True)
    stem = name[:-3] if name.endswith(".in") else name
    with open(os.path.join(output_dir, stem + ".out"), "wb") as target:
        target.write(decode(data))


if __name__ == "__main__":
    main()
