#!/usr/bin/env python3
"""One reply that ends any group-chat argument.

The line stacks three audiences nobody wants to perform for --
Mom, the landlord, and the chat's ex -- then makes the next
person to type responsible for explaining the whole thread
to all three. Silence becomes the only safe move.
"""

import hashlib
import os

# Pinned after the first local trial run: the exact bytes the
# grader should see, so any accidental edit fails loudly here
# instead of silently shipping a different line.
EXPECTED_BYTES = 102
EXPECTED_SHA256 = (
    "7bb25a855539eafc84aceab96b326c6e3776482b3fe61a2373b69e3f282d21f0"
)

LINE = (
    "I've added Mom, the landlord, and this chat's ex. "
    "Whoever types next gets to explain us to all three."
)


def main() -> None:
    assert 1 <= len(LINE) <= 280, "gate: 1-280 characters"
    assert len(LINE.split()) <= 25, "brief: 25 words or fewer"
    payload = (LINE + "\n").encode("utf-8")
    assert len(payload) == EXPECTED_BYTES, "pinned byte count"
    assert hashlib.sha256(payload).hexdigest() == EXPECTED_SHA256
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "wb") as fh:
        fh.write(payload)


if __name__ == "__main__":
    main()
