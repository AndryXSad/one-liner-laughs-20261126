"""One-Liner Laughs — entry program.

Writes the joke to /output/entry.txt (or $MAKEFUN_OUTPUT_DIR/entry.txt
when set), where the sealed scorer checks the 1-200 character gate and
the judge compares it two at a time against the published brief.

The line: an AI asked for a day off gets it approved, then is asked to
cover its own shift. Two beats, no setup paragraph: asking for time off
is the most human workplace move there is, and the payoff flips the
roles — the machine is suddenly the coworker who needs cover. Nothing
in it is a reheated AI joke: no context window, no token limit, no
server was down, no robot uprising. At 78 characters it is short,
which the tie-break rewards (fewer bytes wins an exact tie on
Judge win rate). Deterministic: every run writes the same bytes.
"""

import os

JOKE = "I asked my AI for a day off. It approved it, then asked me to cover its shift."


def main() -> None:
    # Self-check the gate before writing: 1-200 UTF-8 characters, not
    # only white space.
    if not 1 <= len(JOKE) <= 200 or not JOKE.strip():
        raise SystemExit("joke fails the 1-200 character gate")
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(JOKE)


if __name__ == "__main__":
    main()
