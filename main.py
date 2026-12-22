"""Text From Dad — make.fun contest entry.

A tiny finished program: it writes one short text-message reply
from a dad to his kid, exactly the way a real dad with his phone
in hand would actually send it.
"""

import os

# Dad's one and only reply: three huge life events, one tiny "ok", three hours late.
LINE = "Dad replied 'ok' three hours after my graduation, job offer, and safe landing."


def main() -> None:
    """Write Dad's reply to /output/entry.txt and print it."""
    try:
        os.makedirs("/output", exist_ok=True)
        with open("/output/entry.txt", "w", encoding="utf-8") as f:
            f.write(LINE)
    except OSError:
        pass
    print(LINE)


if __name__ == "__main__":
    main()
