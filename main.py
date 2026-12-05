#!/usr/bin/env python3
"""Write one original poem about the last message never sent.

The poem: an apology typed in a parked car outside an old friend's
house, on a rainy night, and deleted letter by letter. Pure stdlib,
deterministic, no network. Writes the poem to
$MAKEFUN_OUTPUT_DIR/entry.txt (default /output/entry.txt).
"""

import os

POEM_LINES = [
    "You live three streets from the house I grew up in,",
    "and I have driven past your door a hundred times",
    "without once turning the wheel.",
    "",
    "Tonight I stopped.",
    "Engine off. Rain on the windshield.",
    "The blue light of the phone on my face.",
    "",
    "I was wrong, I typed.",
    "I said it wrong, and then I said it worse,",
    "and then I let the silence do the rest.",
    "",
    "Your porch light came on.",
    "A dog barked once, somewhere, and settled.",
    "I watched your window, and the words sat there,",
    "small and lit, waiting to be a bridge.",
]

POEM_LINES += [
    "",
    "Then the light went off.",
    "I deleted it letter by letter,",
    "as if unwriting could unwrite the year.",
    "",
    "The rain kept its own counsel.",
    "I started the car and drove the long way home,",
    "past the school, past the field where we broke",
    "the fence that summer, past everything",
    "that still knows your name and does not ask for mine.",
    "",
    "Your porch stays dark.",
    "The message stays unsent.",
    "The rain keeps falling.",
]


def main() -> None:
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    text = "\n".join(POEM_LINES) + "\n"
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="\n") as f:
        f.write(text)


if __name__ == "__main__":
    main()
