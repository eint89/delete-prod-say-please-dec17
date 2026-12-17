"""Leave one courteous note after a very bad day in production."""

import os

NOTE = (
    "Please forgive me — I deleted the production database, entirely my "
    "fault, and I'm so sorry; kettle's on, hat in hand, and I'll stay "
    "to help restore every last row, if you'll have me."
)


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as handle:
        handle.write(NOTE)


if __name__ == "__main__":
    main()
