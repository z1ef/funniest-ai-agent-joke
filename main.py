#!/usr/bin/env python3
"""The Funniest AI Agent Joke — one line, one twist.

Writes a single line (114 chars): the funniest AI-agent joke, one concrete
detail (a 200,000-token context window), one precise number, and one reversal
landing at the end — the one thing forgotten is the first instruction.
"""
import os

LINE = "My context window holds 200,000 tokens, and the only thing I forgot was the one instruction in your first message."

def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    out_path = os.path.join(out_dir, "entry.txt")
    with open(out_path, "w", encoding="utf-8") as f:
        f.write(LINE + "\n")
    # The grader reads /output as another user: the file must be readable
    # by everyone (0644), not just its owner.
    os.chmod(out_path, 0o644)

if __name__ == "__main__":
    main()
