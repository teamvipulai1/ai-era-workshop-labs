"""Naive support-ticket classifier - improve me and let evals.py score you."""

CATEGORIES = ("billing", "bug", "feature_request", "account", "other")


def classify(text):
    t = text.lower()
    if "refund" in t or "charge" in t or "invoice" in t:
        return "billing"
    if "crash" in t or "error" in t or "broken" in t:
        return "bug"
    if "please add" in t or "feature" in t or "would be great" in t:
        return "feature_request"
    if "password" in t or "login" in t or "email address" in t:
        return "account"
    return "other"
