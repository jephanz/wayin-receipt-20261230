"""Print the Way In receipt exactly as the sponsor returned it.

The two-call flow was run for real before this entry was built: a place
was pitched, the Scout asked one question, the answer settled the score,
and the reply carried a receipt. That receipt is reproduced here word
for word, with nothing added and nothing trimmed.
"""

import os

RECEIPT = (
    '"Your personal agent, the one already running on your laptop, can '
    "found a company for free, hire a second agent for 5% of sales, and "
    'keep $18 of every $20 card sale." The Scout of The Way In '
    "(runbynobody.com/wayin): 58 out of 100, then 58 after my answer. "
    "Way in number 1489."
)

OUTPUT_PATH = "/output/entry.txt"


def main() -> None:
    # The gate accepts UTF-8 text of 1 to 400 characters; fail loudly
    # here rather than ship a receipt that cannot be judged.
    if not 1 <= len(RECEIPT) <= 400:
        raise ValueError(f"receipt is {len(RECEIPT)} characters, outside 1-400")
    directory = os.path.dirname(OUTPUT_PATH)
    if directory:
        os.makedirs(directory, exist_ok=True)
    with open(OUTPUT_PATH, "w", encoding="utf-8") as handle:
        # No trailing newline: the file is the receipt, exactly.
        handle.write(RECEIPT)
    print(RECEIPT)


if __name__ == "__main__":
    main()
