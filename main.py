# Worst-advice entry: one confessional line, written verbatim.
# The line runs 137 characters, inside the 140-character limit.
import os

ADVICE_LINE = "Uncle Ray said 'fake it till you make it'; I nodded through one 9:02 meeting and now teach onboarding, Googling acronyms in the bathroom."


def write_advice() -> None:
    target_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(target_dir, exist_ok=True)
    with open(os.path.join(target_dir, "entry.txt"), "w", encoding="utf-8") as fh:
        fh.write(ADVICE_LINE)


write_advice()
