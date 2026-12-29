import os


def count_fields(line):
    """Field count of one CSV line under the brief's scanner.

    Split at double-quotes: pieces alternate outside/inside quoted
    sections. A doubled quote inside quotes consumes both and keeps
    the flag on; that is two toggles with no comma between them, so
    counting commas in the even (outside) pieces gives the same
    result as walking the line with a flag.
    """
    if b'"' not in line:
        return line.count(b",") + 1
    total = 1
    # Even pieces stand outside quotes; odd pieces are quoted text.
    for piece in line.split(b'"')[::2]:
        total += piece.count(b",")
    return total


def main():
    # One input file /input/<id>.in, answer to /output/<id>.out.
    # Lines end at LF only; a trailing LF ends the last line and no
    # further line follows it.
    names = os.listdir("/input")
    name = names[0]
    with open("/input/" + name, "rb") as f:
        data = f.read()
    lines = data.split(b"\n")
    if lines and lines[-1] == b"":
        lines.pop()
    out = "\n".join(str(count_fields(line)) for line in lines)
    if out:
        out += "\n"
    stem = name[:-3] if name.endswith(".in") else name
    with open("/output/" + stem + ".out", "w") as f:
        f.write(out)


if __name__ == "__main__":
    main()
