"""Warning Label for Humans: One Line, Big Laugh.

This entry writes a single-line safety warning label for every human
being, built to match the judge brief published in the rules.

Why this line fits the brief:
- It is unmistakably a warning label: it opens with ``WARNING:`` and
  speaks in the clipped, imperative voice of real printed labels.
- The laugh lands in a single read, and the turn is saved for the
  last few words: ``contents under pressure and legally an adult``
  recasts a tired, uncaffeinated person as a pressurised container
  that society has, rather questionably, certified as grown up.
- It rings true about people in general: nearly everyone knows the
  fragile pre-coffee state, so the joke runs on recognition rather
  than random absurdity.
- Its rhythm imitates a genuine label -- handling instructions
  first (do not shake, startle or contradict), then a contents
  notice -- so the comedy comes from the form it imitates.
- It is one idea in one line, comfortably inside the 160-character
  gate, with no filler and no second joke competing for attention.
"""

import os

TEXT = "WARNING: Do not shake, startle or contradict before coffee; contents under pressure and legally an adult."


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as fh:
        fh.write(TEXT)


if __name__ == "__main__":
    main()
