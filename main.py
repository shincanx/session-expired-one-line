"""One-line rewrite of the 'your session has expired' notice.

The entry is a single line of at most 199 characters: it keeps the
polite login request, then turns the knife on the work the timeout
just destroyed. The punchline lands on the last words.
"""

import os

LINE = "Your session has expired. Please log in again and retype everything \u2014 the form remembers your password, just not the 40 minutes you spent on it."

assert len(LINE) <= 199, "entry line exceeds the 199-character limit"

out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
os.makedirs(out_dir, exist_ok=True)
with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
    f.write(LINE + "\n")
