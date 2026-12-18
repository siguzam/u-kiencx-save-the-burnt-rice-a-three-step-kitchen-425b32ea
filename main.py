import os

TITLE = "Save the Top Layer"
STEPS = """1. Off the heat, don't stir: spoon only the pale top rice into a clean bowl, leaving browned grains behind.
2. Cover with a damp cloth 5 minutes; the steam lifts the smoky smell without wetting the grains.
3. Fluff with a fork, add butter or a squeeze of lemon, serve at once."""


def check(text):
    assert 1 <= len(text) <= 280, len(text)
    lines = text.splitlines()
    assert len(lines) == 3, lines
    assert [ln[:2] for ln in lines] == ["1.", "2.", "3."]
    return text


def main():
    out = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out, exist_ok=True)
    with open(os.path.join(out, "entry.txt"), "w", encoding="utf-8") as fh:
        fh.write(check(STEPS))
    print(len(STEPS), "chars")


if __name__ == "__main__":
    main()
