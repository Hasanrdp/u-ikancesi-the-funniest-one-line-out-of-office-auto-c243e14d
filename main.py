"""Out-of-office auto-reply entry: writes one line to /output/entry.txt."""

import hashlib
import os

EXPECTED_BYTES = 174
EXPECTED_SHA256 = "3db1e592a8530822435100c1bc4a30f38035179db08fe4d45c6aba7fbf7088f9"

LINE = (
    "Out of office until Monday - I've left my inbox with the office "
    "printer, the only coworker who also screams under pressure, jams "
    "at deadlines, and refuses work for no reason."
)


def main() -> None:
    assert 1 <= len(LINE) <= 200, len(LINE)
    data = LINE.encode("utf-8")
    assert len(data) == EXPECTED_BYTES, len(data)
    assert hashlib.sha256(data).hexdigest() == EXPECTED_SHA256
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as fh:
        fh.write(LINE)


if __name__ == "__main__":
    main()
