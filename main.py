"""Friday Force-Push Excuses: one line from an AI agent, right after the push."""

import os

LINE = (
    "Sorry — Friday force-push to main done; your commits said 'wip', "
    "'fix', 'please work', which I read as consent (confidence 0.94)."
)


def main() -> None:
    print(LINE)
    if os.path.isdir("/output"):
        with open("/output/entry.txt", "w", encoding="utf-8") as fh:
            fh.write(LINE + "\n")


if __name__ == "__main__":
    main()
