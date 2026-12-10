#!/usr/bin/env python3
"""Convert a terminal capture with ANSI colours into the spans of templates/proof.html.

A proof page shows captures that are never edited (METHOD section 4, The end of a delivery). Converting them by
hand would mean retyping them; this script does it mechanically, so the text inside <pre> is the output as it came.

    CLICOLOR_FORCE=1 FORCE_COLOR=1 <command> > capture.ansi 2>&1; echo "exit $?"
    python3 ansi2html.py capture.ansi > capture.html

Reads the files named (or stdin), writes the HTML to put inside <pre>. Standard library only.
"""

import html
import re
import sys

# SGR codes to the classes of the template: r red, g green, y yellow, c cyan or blue, d dim, b bold.
CLASSES = {
    "1": "b", "2": "d",
    "31": "r", "91": "r", "32": "g", "92": "g", "33": "y", "93": "y",
    "34": "c", "94": "c", "36": "c", "96": "c", "90": "d",
}
SGR = re.compile(r"\x1b\[([0-9;]*)m")
# Every other escape sequence (cursor moves, erase, OSC titles and links) carries no text: it is dropped.
OTHER = re.compile(r"\x1b\][^\x07\x1b]*(?:\x07|\x1b\\)|\x1b\[[0-9;?]*[A-Za-z]|\x1b[()][A-Z0-9]")


def convert(text: str) -> str:
    text = text.replace("\r\n", "\n")
    out, active, pos = [], [], 0

    def emit(segment: str) -> None:
        segment = OTHER.sub("", segment)
        if not segment:
            return
        escaped = html.escape(segment, quote=False)
        out.append(f'<span class="{" ".join(active)}">{escaped}</span>' if active else escaped)

    for match in SGR.finditer(text):
        emit(text[pos:match.start()])
        for code in (match.group(1) or "0").split(";"):
            if code in ("0", ""):
                active = []
            elif code in ("22",):
                active = [c for c in active if c not in ("b", "d")]
            elif code in ("39",):
                active = [c for c in active if c in ("b", "d")]
            elif code in CLASSES and CLASSES[code] not in active:
                if CLASSES[code] in ("r", "g", "y", "c"):
                    active = [c for c in active if c not in ("r", "g", "y", "c")]
                active.append(CLASSES[code])
        pos = match.end()
    emit(text[pos:])
    return "".join(out).rstrip("\n")


def main() -> int:
    paths = sys.argv[1:]
    texts = [open(p, encoding="utf-8", errors="replace").read() for p in paths] if paths else [sys.stdin.read()]
    sys.stdout.write("\n".join(convert(t) for t in texts) + "\n")
    return 0


if __name__ == "__main__":
    sys.exit(main())
