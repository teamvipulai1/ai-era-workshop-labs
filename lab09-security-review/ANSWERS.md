# Vulnerabilities (7)
1. `get_user` - **SQL injection**. Use parameterised query: `execute(
   "SELECT * FROM users WHERE id = ?", (user_id,))`.
2. `hash_password` - **MD5, unsalted**. Use bcrypt/argon2 with a per-user salt.
3. `run_export` - **command injection** (`shell=True` + concatenation). Use a
   list of args and `shell=False`; validate `report_name` against an allowlist.
4. `read_upload` - **path traversal**. Resolve and confirm the path stays under
   base: `os.path.realpath` + `startswith` check; reject `..`.
5. `API_TOKEN` - **hardcoded secret**. Load from env / secret manager; rotate.
6. `make_reset_token` - **predictable token**. Use `secrets.token_urlsafe`.
7. `is_admin` - **broken authz**. Never trust client headers; verify a signed
   session/role server-side.

Eyeball-catchable: 1,2,5,7. SAST/tooling more reliably: 3,4,6.
Mapped to the deck: this is why RED-tier code (slide 31) is expert-gated.
