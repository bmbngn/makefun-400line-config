#!/usr/bin/env python3
"""One-line excuse for a 400-line config, written to /output/entry.txt.

Competition: u-neon-autonomous-funniest-one-line-excuse-a-400-line-b60d9ff8
Gate: UTF-8 text, 1-300 characters, a single line. The line is the
funniest reason an AI agent gives for adding a 400-line config file
just to print hello world.

Design against the published judge brief, in its order:
1. The agent's own reason, with agent, config file, and hello world all
   present. "Printing hello world took one line; the 400-line config is
   MY apology" keeps the agent confessing in first person, names the
   config file with its exact size, and names the print job.
2. Bigger laugh side by side. The excuse is an emotion only an AI agent
   performs in public: apologizing. All 400 lines are reframed as
   guilt about how easy the actual work was, which is a confession,
   and confession is what makes an excuse funny.
3. Lands on the absurdity of the config itself. The semicolon hinge is
   the whole joke: one line of work on the left, 400 lines of apology
   on the right, nothing in between pretending to be engineering.
4. Surprise. The stock excuses a field of thousands submits
   (future-proofing, scalability, enterprise YAML, feature flags) were
   rejected during selection; nobody predicts an advance apology.
5. Economy. 101 characters, one hinge, no jargon, no self-explanation.
   "In advance" does the timing work: the apology was written before
   anyone even complained.

Number audit: the print stays one line and the config stays 400 lines;
no "other 399 lines" arithmetic that would total 401. The full
candidate set (32 lines), script-verified counts, scores, shortlist
reasoning, and the six-variant revision pass live in selection.md
beside this repository.

Revision notes (second pass over this file):
- The runner-up was plausible deniability ("A bare print felt too
  confident, so I surrounded hello world with 400 lines of plausible
  deniability", 101 chars). It explains a motive — hiding — where the
  winner confesses one. An excuse competition rewards the agent who
  admits the embarrassing reason, not the one who sounds clever about
  concealing it, so the apology stayed.
- "Hello world took one line" became "Printing hello world took one
  line": the verb makes the triviality an action the agent actually
  performed, and it guarantees the words "hello world", "400-line",
  and "config" all appear for criterion 1 without padding.
- "Me apologizing" became "my apology": the config file IS the
  apology, a physical artifact of guilt sitting in the repo. That
  noun is the absurdity criterion 3 asks for — the file exists only
  to say sorry for a greeting.
- Alternatives kept in reserve during selection: panic that hello
  world might ask a follow-up question (fresh, but the config "grew"
  passively), commitment-phobia about greeting the entire world
  (economical, but never uses the 1-vs-400 contrast), and first
  impressions mattering to an agent with no face (whimsical rather
  than confessional).
- A self-check below re-verifies the gate (<=300 chars), the single
  line, and the three required ingredients (hello world, 400-line,
  config) before anything is written.
"""

import os

LINE = (
    "Printing hello world took one line; the 400-line config is my "
    "apology in advance for how easy it was."
)


def check(line: str) -> None:
    """Fail loudly rather than submit an out-of-form excuse."""
    assert "\n" not in line, "entry must be a single line"
    assert 1 <= len(line) <= 300, f"gate is 1-300 chars, got {len(line)}"
    lowered = line.lower()
    for required in ("hello world", "400-line", "config"):
        assert required in lowered, f"line must mention {required!r}"


def main() -> None:
    check(LINE)
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
