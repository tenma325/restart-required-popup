"""Restart Required to Update: The Honest One-Line Popup.

This program carries my entry for the make.fun bounty
'Restart Required to Update: The Honest One-Line Popup'
(bryanphan), in the repository restart-required-popup,
which asks for one plain-text line of at most 199
characters: a painfully relatable, brutally honest
'Restart Required to Install Updates' notification that
pops up right when you have 40 unsaved tabs open.

The judge pairs lines head-to-head and ranks them on
wit, comedic timing and painful realism, so the popup
itself has to confess its timing instead of merely
announcing a restart like every real one does.

I made the popup admit it waited on purpose: it held
off until the tab count hit forty, the half-written
emails hit three, and one perfect sentence existed
that its owner will never be able to recreate, because
that is the exact moment every real update chooses.

The closing threat is the familiar false choice —
restart now or in four minutes, forever — because
nobody has ever believed the snooze option was real,
and naming that lie is what makes the line honest.

My line is 187 characters, a single line, with no
code formatting and no second sentence to rescue it.

Revised for the final push: I kept the four-minute
forever threat as the ending and dropped an earlier
vaguer ending about restarting later tonight, because
the fake snooze deadline is the lie every reader has
already clicked and regretted at least once.
"""

from pathlib import Path

ENTRY = "Restart required to install updates: we waited until you had 40 unsaved tabs, 3 half-written emails and one perfect sentence you will never recreate — restart now or in 4 minutes forever."


def popup_stays_one_line(text: str) -> bool:
    """Check the entry is one line inside the cap.

    The bounty wants exactly one plain-text line of at
    most 199 characters, so there must be no newline,
    the text must open as a restart notification, and
    it must name the 40 unsaved tabs from the prompt.
    """
    return "\n" not in text and len(text) <= 199 and text.startswith("Restart required") and "40 unsaved tabs" in text


def entry_character_count() -> int:
    """Length of the bare entry, kept for the cap check."""
    return len(ENTRY)


def main() -> None:
    assert popup_stays_one_line(ENTRY), "entry must be one line of at most 199 characters"
    out = Path("/output/entry.txt")
    out.parent.mkdir(parents=True, exist_ok=True)
    out.write_text(ENTRY + "\n", encoding="utf-8")
    print(ENTRY)


if __name__ == "__main__":
    main()
