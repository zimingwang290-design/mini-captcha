"""A module for the funniest CAPTCHA one-liner contest entry."""

import os
import pathlib

ENTRY_TEXT = "I saw your cursor hesitate over that bicycle handlebar, so let us both pretend you are organic and try nine more squares of parking meters."
MAX_CHARS = 200


def main():
    assert 1 <= len(ENTRY_TEXT) <= MAX_CHARS and ENTRY_TEXT.strip(), (
        f"ENTRY_TEXT must be 1-{MAX_CHARS} characters and non-blank"
    )

    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    out_path = pathlib.Path(output_dir)
    out_path.mkdir(parents=True, exist_ok=True)

    file_path = out_path / "entry.txt"
    file_path.write_text(ENTRY_TEXT, encoding="utf-8")
    file_path.chmod(0o644)

    print(len(ENTRY_TEXT))


if __name__ == "__main__":
    main()
