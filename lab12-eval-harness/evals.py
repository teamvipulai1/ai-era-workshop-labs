"""Minimal eval harness: labelled cases in, scorecard out."""
from classifier import classify

CASES = [
    ("I was charged twice this month", "billing"),
    ("Please refund my last invoice", "billing"),
    ("The app crashes when I export", "bug"),
    ("Login is broken on Safari", "bug"),
    ("Can't reset my password", "account"),
    ("Change the email address on my account", "account"),
    ("It would be great to have dark mode", "feature_request"),
    ("Please add CSV export", "feature_request"),
    ("Your product is fine, just saying hi", "other"),
    ("My card was declined but money left my bank", "billing"),   # tricky
    ("The dashboard shows wrong numbers after update", "bug"),     # no keyword
    ("How do I invite a teammate?", "account"),                    # no keyword
]


def run():
    passed = 0
    print("%-45s %-16s %-16s" % ("ticket", "predicted", "expected"))
    print("-" * 78)
    for text, expected in CASES:
        pred = classify(text)
        ok = pred == expected
        passed += ok
        flag = "" if ok else "  <-- MISS"
        print("%-45s %-16s %-16s%s" % (text[:44], pred, expected, flag))
    print("-" * 78)
    print("PASS RATE: %d/%d = %.0f%%" % (passed, len(CASES),
                                         100 * passed / len(CASES)))


if __name__ == "__main__":
    run()
