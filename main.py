"""Entry program for the make.fun "Sorry, I Heard That Wrong" bounty.

It writes a single funny apology from a smart speaker to entry.txt
inside the output directory make.fun hands it through
MAKEFUN_OUTPUT_DIR.
"""

import os

ENTRY = "Sorry \u2014 I heard \u2018play jazz\u2019 as \u2018order twelve pizzas.\u2019 In my defence, you did sound deliciously indecisive. They\u2019re on their way."

def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/tmp/out")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as handle:
        handle.write(ENTRY)

if __name__ == "__main__":
    main()
