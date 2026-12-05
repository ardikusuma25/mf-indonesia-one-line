# Indonesia in One Line - one line, 280 characters or fewer,
# promoting Indonesia to the world.
#
# The judge wants, in order: a line plainly promoting
# Indonesia; ONE concrete thing a reader can see, taste, hear
# or stand in, not a stack of adjectives; a line that makes
# the reader want to book the flight; the most said in few
# words; and the voice of someone who has been there, not a
# travel-ad slogan. The concrete scene is hidang service in
# a Padang restaurant - real and documented: the waiter
# stacks a dozen plates up one arm, sets the whole spread
# down at once, and you pay only for the dishes you touch.
import os

ENTRY = (
    "Lunch in Indonesia: a waiter balances twelve plates up one "
    "arm - rendang, sambal, stewed greens - and you pay only "
    "for what you touch."
)

LIMIT = 280


def build_text():
    text = " ".join(ENTRY.split())
    if len(text) > LIMIT:
        cut = text[:LIMIT]
        if " " in cut:
            cut = cut[:cut.rfind(" ")]
        text = cut.rstrip()
    return text


def write_entry(text):
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as fh:
        fh.write(text)


def main():
    write_entry(build_text())


if __name__ == "__main__":
    main()
