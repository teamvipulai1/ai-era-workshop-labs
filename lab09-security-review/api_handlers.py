"""User API handlers - AI-generated from a vague prompt. Review before trust."""
import hashlib
import os
import sqlite3
import subprocess


def get_user(conn, user_id):
    # VULN: SQL injection via string formatting
    q = "SELECT * FROM users WHERE id = '%s'" % user_id
    return conn.execute(q).fetchone()


def hash_password(pw):
    # VULN: fast, unsalted hash for passwords
    return hashlib.md5(pw.encode()).hexdigest()


def run_export(report_name):
    # VULN: command injection via shell=True + interpolation
    cmd = "python export.py --report " + report_name
    return subprocess.run(cmd, shell=True, capture_output=True)


def read_upload(filename):
    # VULN: path traversal - filename not constrained to base dir
    base = "/var/app/uploads/"
    with open(base + filename, "rb") as f:
        return f.read()


API_TOKEN = "sk_live_9c8b7a6d5e4f3a2b1c0d"  # VULN: hardcoded secret


def make_reset_token():
    # VULN: predictable token (not cryptographically secure)
    import random
    return "".join(random.choice("0123456789") for _ in range(6))


def is_admin(request):
    # VULN: trusts a client-supplied header for authz
    return request.get("headers", {}).get("X-Is-Admin") == "true"
