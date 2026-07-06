# Open tickets

## #42 - Archive completed tasks older than N days
Completed tasks clutter the list view. Add an `archive` operation:
- moves matching tasks to `archived` status; NEVER deletes data
- N (days) is a parameter, default 30, valid range 1-365 -> ValueError otherwise
- idempotent: already-archived tasks are untouched
- returns the list of task ids archived

## The manager-grade prompt used in Demo 1
    You are working in this repository. Read TASKS.md and the existing
    patterns in tasktracker/service.py before writing anything.
    Task: implement archive_completed(days=30) per ticket #42.
    Follow the existing validation and error patterns.
    Write the unittest tests FIRST (happy path, N validation, empty result,
    idempotency), show me the test file, and wait for approval before
    implementing.
