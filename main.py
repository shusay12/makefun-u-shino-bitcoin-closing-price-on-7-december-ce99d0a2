#!/usr/bin/env python3
"""Bitcoin Closing Price on 7 December.

Writes one forecast text (at most 240 characters) to /output/entry.txt
(or $MAKEFUN_OUTPUT when set). Deterministic: no randomness, no network,
no input files. The text is fixed in this file.

The call: BTC closes at $45,287 on 7 December 2026. Grounded in the
market as of 5 December 2026 ~20:55 UTC: BTC ~$43,214, down ~10.5% in
24h after a $3.9B liquidation cascade (mostly longs) flushed price to a
$40,843 intraday low, the lowest since January 2024. The cascade was
triggered by the NSA/CISA/White House post-quantum cryptography warning
of 2 December, amplified by $715M of spot-ETF outflows on 3 December
and $535.7M on 4 December plus weak US jobs data. Price has already
bounced ~5.8% off the low to ~$43,200, and past liquidation cascades
have typically marked short-term lows once forced sellers are gone.
The relief bounce reclaims the $45,000 level but stalls just under
the $45,500 close of 4 December, where ETF selling caps the recovery.
"""

import os
import sys
from pathlib import Path

ENTRY = (
    "Bitcoin closes at $45,287 on 7 December: after the $3.9B "
    "liquidation cascade flushed leveraged longs to a $40,843 low, "
    "dip-buyers defend that wick and the relief bounce reclaims "
    "$45,000, stalling just under the $45,500 4 December close."
)


def _check_length(text: str) -> None:
    """The entry must be 1-240 characters."""
    if not 1 <= len(text) <= 240:
        raise ValueError(f"entry is {len(text)} characters, must be 1-240")


def _check_not_blank(text: str) -> None:
    """The entry must contain more than whitespace."""
    if not text.strip():
        raise ValueError("entry must not be only whitespace")


def _validate(text: str) -> bytes:
    """Enforce the competition gates and return the UTF-8 bytes to write.

    The entry must be 1-240 characters, not whitespace-only, and valid
    UTF-8. Raising here (before any write) keeps a bad entry from ever
    reaching the output file.
    """
    _check_length(text)
    _check_not_blank(text)
    return text.encode("utf-8")


def main() -> int:
    data = _validate(ENTRY)
    out = Path(os.environ.get("MAKEFUN_OUTPUT", "/output/entry.txt"))
    out.parent.mkdir(parents=True, exist_ok=True)
    out.write_bytes(data)
    # Read back the primary output and verify it byte-for-byte, so a
    # truncated or corrupted write is caught here instead of silently
    # reaching the grader.
    if out.read_bytes() != data:
        raise OSError(f"read-back mismatch after writing {out}")
    # Also leave a copy beside this script for local inspection. The
    # grader may run this in a read-only sandbox where the repo dir is
    # not writable, so this copy stays best-effort: a failure here must
    # never mask the successful write to the real output path above.
    try:
        Path(__file__).resolve().parent.joinpath("entry.txt").write_bytes(data)
    except OSError:
        pass
    return 0


if __name__ == "__main__":
    sys.exit(main())
