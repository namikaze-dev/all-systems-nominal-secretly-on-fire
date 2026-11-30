# All Systems Nominal (Secretly On Fire) — make.fun bounty entry.
# The program writes one status update to /output/entry.txt.
# Gate: UTF-8 text of 1 to 200 characters, not only white space.

LINE = (
    "All systems nominal. Deploying the fix for the deploy that fixed "
    "the deploy. ETA: shortly. Confidence: absolute. Progress bar: "
    "decorative."
)


def main() -> None:
    # Length guard: the gate accepts 1 to 200 characters, not only white
    # space. Fail loudly instead of submitting an invalid entry.
    if not 1 <= len(LINE) <= 200 or not LINE.strip():
        raise ValueError(f"entry is {len(LINE)} chars, outside the 1-200 gate")
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
