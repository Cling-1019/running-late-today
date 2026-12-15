"""One-line alibi involving a very judgmental navigation voice."""

import os


def reason_for_delay():
    culprit = "my GPS"
    offence = "said 'recalculating' with such disappointment"
    consequence = "that I had to pull over and apologize to it first"
    return f"I'm late because {culprit} {offence} {consequence}."


def emit(text):
    text = " ".join(text.split())  # keep the alibi to exactly one line
    if len(text) > 200:
        raise ValueError("late excuse exceeds the 200-char limit")
    target_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    os.makedirs(target_dir, exist_ok=True)
    entry_path = os.path.join(target_dir, "entry.txt")
    with open(entry_path, "w", encoding="utf-8") as stream:
        stream.write(text)
    print(text)


emit(reason_for_delay())
