"""One sentence: the text message that was never sent.

Gate self-checks: exactly one sentence, no explanation, drove past
twice, never knocked, birthday used as cover for the feeling.
"""
from pathlib import Path

# R3 champion, final: drove past twice, never knocked, birthday as cover.
LINE = (
    "I drove past your street twice tonight and still couldn't "
    "knock, so happy birthday, I guess."
)


def check(line: str) -> None:
    assert 1 <= len(line) <= 200, len(line)
    assert "\n" not in line and line.strip() == line
    assert line.count(".") == 1 and line.endswith(".")
    assert "!" not in line and "?" not in line
    for required in ("drove past your street twice", "couldn't knock", "happy birthday, I guess"):
        assert required in line, required


def main() -> None:
    check(LINE)
    out = Path("/output/entry.txt")
    out.parent.mkdir(parents=True, exist_ok=True)
    out.write_text(LINE, encoding="utf-8")
    print(LINE)


if __name__ == "__main__":
    main()
