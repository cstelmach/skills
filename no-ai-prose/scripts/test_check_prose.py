"""Run: python3 -m pytest test_check_prose.py"""
import pathlib
import re
import subprocess
import sys

import pytest

from check_prose import RULES, check

HERE = pathlib.Path(__file__).parent
SAMPLES = {
    "em dash": ["It works — mostly.", "It works -- mostly.", "It works – mostly."],
    "semicolon": ["It failed; we retried."],
    "chat leftover": ["Great question! Yes.", "Dear [Your Name],", "See https://a.org/?utm_source=chatgpt.com"],
    "run-up": ["Here's the thing: it fails.", "It is worth\nnoting that it fails."],
    "importance flag": ["This matters because it fails.", "It fails. That matters.", "Why clean data matters"],
    "empty closer": ["In conclusion, it works.", "It works. Ultimately, it works."],
    "empty contrast": ["It is not just fast.", "It isn't a bug. It's a feature.", "It's more than a tool.", "This is a plan, not a promise.", "There was no warning and no queue, just slow mornings."],
    "phantom objection": ["To be clear, it works."],
    "dramatic fragment": ["It is free. The catch? It is slow.", "No setup, no config."],
    "-ing rider": ["Sales rose, highlighting the demand."],
    "deep saying": ["At its core, it is a list.", "It adds another layer."],
    "inflation": ["It plays a crucial role.", "A seamless setup."],
    "stock word": ["We leverage a dependable tool."],
    "dodged is": ["It serves as a cache."],
    "vague authority": ["Experts agree on it."],
    "stacked hedge": ["It could potentially fail."],
    "acting thing": ["The parser swallows the error.", "The data tells us little."],
    "decoration": ["## \U0001F680 Launch", "## The Best Way to Start", "- **A:** x\n- **B:** y\n- **C:** z"],
    "text about itself": ["This document describes the cache."],
}
CLEAN = """---
title: a; b
---
# How to rotate a token

Rotate the token every 24 hours (Smith 2020, p. 5; Jones 2021) or after a leak [@a; @b].
The range is 20–25 pages &amp; `a; b — c` is code. She said "it matters; trust me" and left.
- first item
- a well-known item

```
x = 1; y = 2 -- note
```

1. Indented code:

   ```bash
   git checkout -- file; ls
   ```

The cost is $x; y$ in maths. Accuracy may fall in small samples. The study did not run, but the test passed.
Pick work that matters to you, when you think about it, and say what the thing is for.
"""


def patterns(text):
    return {name for _, _, name, _ in check(text)}


@pytest.mark.parametrize("name,text", [(n, t) for n, texts in SAMPLES.items() for t in texts])
def test_pattern_is_found(name, text):
    assert name in patterns(text)


def test_every_rule_has_a_sample():
    assert {name for _, name, _ in RULES} == set(SAMPLES)


def test_clean_text_and_skipped_parts_stay_silent():
    assert check(CLEAN) == []


@pytest.mark.parametrize("text", [
    'We bought a 24" monitor; it broke. She called it "fine" and left.',
    '"' + "word " * 90 + 'end" he wrote; we left. She said "fine" and left.',
    "```npm install x```\n\nIt merges logs; fine.\n\n```\nls\n```\n",
    "We doubled R&D; sales rose.",
    "We were sad :( In 2019; then nothing.\n\n1) First item",
])
def test_prose_next_to_skipped_parts_is_still_read(text):
    assert patterns(text) == {"semicolon"}


def test_ordinary_sentences_raise_no_never_finding():
    text = ("Backups run at the end of the day. This is the power supply. She works as an AI researcher. "
            "It is important to notify the lab. Would you like me to bring the slides? She answered honestly, and left.")
    assert check(text) == []


def test_line_numbers_survive_skipped_blocks():
    assert [line for line, *_ in check("```\na; b\n```\nIt failed; we left.")] == [4]


def test_exit_code_reports_never_findings():
    run = lambda text: subprocess.run([sys.executable, HERE / "check_prose.py"], input=text, text=True, capture_output=True, timeout=20).returncode
    assert (run("It failed; we left."), run("It serves as a cache."), run("## ANTHROPIC_DEFAULT_SONNET_MODEL variable")) == (1, 0, 0)


def test_skill_explains_every_pattern_at_the_same_level():
    never, avoid = (HERE.parent / "SKILL.md").read_text(encoding="utf-8").split("### Avoid")
    for level, name, _ in RULES:
        assert re.search(rf"^\| {re.escape(name)} \|", never if level == "NEVER" else avoid, re.M), name
