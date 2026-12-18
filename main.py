"""LateAgain — writes the entry text (a short, send-ready late excuse) to /output/entry.txt."""

import os

ENTRY = """LateAgain turns a panicked commute into one polished, send-ready excuse in seconds — pick your delay, tap once, and text your boss before the elevator opens.

• 200+ one-liners by traffic, weather, pets, and plumbing
• Tone slider: sheepish, professional, or shameless
• One-tap copy for Slack, email, or iMessage

Today's favorite: “Sorry I'm late — my GPS rerouted me through my own bad decisions, and traffic there was terrible.”

Download LateAgain and make being late sound almost planned."""


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
