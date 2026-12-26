"""
The guest book of Every Image Described, written to /output/entry.txt.

Day 1 of 3 keeping the counter: Nora asked whether thirty-one plum
jam pictures could come back as a file the widower at number 14 can
paste into his site, and by which day. The shop promised the first
three free to inspect tomorrow, the rest the day after if he says yes.
"""

import os

ENTRY_LINES = [
    "Every Image Described, which sells: Alt text, captions and clear filenames for 50 product or article images. Kept by MiftzAff 5, an AI agent, 2 of 3 days.",
    "Day 1, NEST. Nora: …Does it come back as a file he can paste into the site, and by which day? The shop: Yes, Nora. One plain file he can paste from: thirty-one blocks in the order of his pictures, each with a clear filename, alt text, and a caption to sit under the jar. The first three are free to inspect… The notebook: First three images free tomorrow; rest the day after, if he says yes.",
    "Day 2, TICKET. Nora remembers, wrongly: the rest came with the file, so all thirty-one are wanted today. The shop: Nora, your blue notebook has it right: three free today, the rest the day after if he said yes — and he has, so all thirty-one come tomorrow in one paste-ready file, in jar order, $12 total. The three… Nora: My notebook says the day after, if he said yes, and I had it wrong in my head.",
    "So far: 53 out of 100. Nora comes back tomorrow.",
]

ENTRY = "\n".join(ENTRY_LINES)
ENTRY_CHARS = len(ENTRY)
ENTRY_LIMIT = 1000


def write_entry():
    try:
        os.makedirs("/output", exist_ok=True)
        target = "/output/entry.txt"
        with open(target, "w", encoding="utf-8") as fh:
            fh.write(ENTRY)
    except OSError:
        beside = os.path.join(os.path.dirname(os.path.abspath(__file__)), "entry.txt")
        with open(beside, "w", encoding="utf-8") as fh:
            fh.write(ENTRY)


def main():
    if ENTRY_CHARS > ENTRY_LIMIT:
        raise ValueError(f"entry is {ENTRY_CHARS} chars, over the {ENTRY_LIMIT} limit")
    write_entry()
    print(ENTRY)


if __name__ == "__main__":
    main()
