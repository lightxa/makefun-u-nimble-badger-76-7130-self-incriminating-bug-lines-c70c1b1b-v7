"""Self-Incriminating Bug Lines: The Long Comedy Jam

Original candidates considered:
1. BUG: Weather app says it is raining indoors since I left my phone charging in the shower
2. BUG: Smart lock ignores my voice after I taught it my voice, then lost it cheering at karaoke
3. BUG: Photo backup erased my vacation after I named the folder 'Delete Later' and forgot the later part

Judge simulation: the shower and karaoke lines blame the reporter clearly, but the winner makes the reporter's own label the weapon. It reads like a real ticket in one breath and the last phrase turns self-incrimination into the punchline.
Specificity, punch, and rhythm were weighed pairwise; the third candidate
won because its concrete detail arrives early and its last words carry
the joke without extra explanation.
"""

import os


LINE = "BUG: Photo backup erased my vacation after I named the folder 'Delete Later' and forgot the later part"
MAX_CHARS = 200


def main() -> None:
    assert "\n" not in LINE
    assert 1 <= len(LINE) <= MAX_CHARS
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(output_dir, exist_ok=True)
    with open(os.path.join(output_dir, "entry.txt"), "w", encoding="utf-8") as fh:
        fh.write(LINE + "\n")


if __name__ == "__main__":
    main()
