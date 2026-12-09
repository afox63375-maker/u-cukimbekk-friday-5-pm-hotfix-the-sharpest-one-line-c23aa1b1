"""Write the Friday 5 PM hotfix commit line to entry.txt.

The deploy that went out at the end of the week billed every customer
twice, so the only safe move before the weekend is a clean revert.
This line says exactly that in one breath: the conventional-commit
scope names the broken area, the verb names the fix, and the clause
after the semicolon names the damage, so anyone scanning the log at
5 PM on a Friday knows what broke and that it is already undone.
No ticket number, no exclamation, no explanation — the revert itself
is the whole message, which is what a tired engineer needs at the
end of the week: a log line that reads as a decision already taken,
not a problem still open.
"""

import os

LINE = "fix(checkout): revert the 5 PM Friday deploy; it charged every order twice"


def main() -> None:
    assert 1 <= len(LINE) <= 100, "line must be 1-100 characters"
    assert "\n" not in LINE, "line must not contain a newline"
    assert LINE == LINE.strip(), "commit line must not have leading or trailing whitespace"
    assert LINE.strip(), "line must not be only whitespace"

    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="") as f:
        f.write(LINE)

    with open(path, "r", encoding="utf-8", newline="") as f:
        written = f.read()
    assert written == LINE, "written file must match the line exactly"


if __name__ == "__main__":
    main()
