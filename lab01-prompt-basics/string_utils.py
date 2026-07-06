"""Tiny string utilities used across the workshop labs."""


def slugify(text: str) -> str:
    """Lowercase, trim, spaces/underscores to hyphens, drop other punctuation."""
    if not text:
        return ""
    out = []
    prev_dash = False
    for ch in text.strip().lower():
        if ch.isalnum():
            out.append(ch)
            prev_dash = False
        elif ch in (" ", "_", "-") and not prev_dash:
            out.append("-")
            prev_dash = True
    return "".join(out).strip("-")


def truncate_middle(text: str, max_len: int, ellipsis: str = "...") -> str:
    """Shorten text to max_len characters by removing the MIDDLE.

    Keeps the start and end, inserts `ellipsis` between them.
    'abcdefghij', 7 -> 'ab...ij'
    If len(text) <= max_len, return text unchanged.
    If max_len <= len(ellipsis), return ellipsis[:max_len].
    Must never return a string longer than max_len.
    """
    raise NotImplementedError("Implement me - see README for the exercise")
