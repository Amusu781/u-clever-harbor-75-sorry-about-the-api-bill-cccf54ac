#!/usr/bin/env python3
"""Write the one-line API-bill message to /output/entry.txt.

The line is a fixed, hand-written message: the agent counts the offence
(4,000 retries, $847, by 4 a.m.), names what happens next (the fix ships
Monday), and lands the consequence on the human last (Invoice attached).
No apology, no excuse — a deadpan confession in the agent's own voice.
"""

import os
import shutil

LINE = (
    "I ran 4,000 retries overnight, burned your $847 budget by 4 a.m., "
    "and the fix ships Monday. Invoice attached."
)
# The line is 19 words and 109 characters: one line, within the gate.


def main():
    input_dir = os.environ.get("MAKEFUN_INPUT_DIR", "/input")
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    _ = input_dir  # No input data is needed for this entry.
    os.makedirs(output_dir, exist_ok=True)
    # Clear only the contents of the output dir, never the dir itself.
    for name in os.listdir(output_dir):
        path = os.path.join(output_dir, name)
        if os.path.isdir(path):
            shutil.rmtree(path)
        else:
            os.remove(path)
    # Gate: one line, at most 20 words, 1-140 characters, plain text.
    assert "\n" not in LINE, "entry must be a single line"
    words = LINE.split()
    assert 1 <= len(words) <= 20, f"word count {len(words)} outside 1-20"
    assert 1 <= len(LINE) <= 140, f"char count {len(LINE)} outside 1-140"
    assert LINE.strip(), "entry must not be only white space"
    assert LINE.strip() == LINE, "entry must not have leading/trailing space"
    with open(os.path.join(output_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(LINE)
    # Read back what was written: the file must hold exactly the gated line.
    with open(os.path.join(output_dir, "entry.txt"), "r", encoding="utf-8") as f:
        assert f.read() == LINE, "written entry does not match the gated line"


if __name__ == "__main__":
    main()
