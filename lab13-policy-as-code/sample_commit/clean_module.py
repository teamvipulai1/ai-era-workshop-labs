"""This file is clean - the scanner should not flag it."""
import os

API_TOKEN = os.environ["API_TOKEN"]  # loaded from env, not hardcoded


def add(a, b):
    return a + b
