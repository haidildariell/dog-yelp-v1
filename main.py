import os
from pathlib import Path

REVIEW = (
    "★★★☆☆ He apologizes to the coffee table he bumps, then steps on my paw "
    "and calls me 'underfoot' — sir, underfoot is my job, and I've held this "
    "post on the blue rug for 7 years."
)


def output_path():
    out_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    out_dir.mkdir(parents=True, exist_ok=True)
    return out_dir / "entry.txt"


def main():
    line = REVIEW
    target = output_path()
    target.write_text(line + "\n", encoding="utf-8")
    try:
        target.chmod(0o644)
    except OSError:
        pass
    print(line)
    print(len(line))


if __name__ == "__main__":
    main()
