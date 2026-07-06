# Lab 03 - Task Tracker (THE Demo 1 Repo)
**Difficulty:** 2/5 | **Module 2, Demo 1** (slides 14-15)

A small, working task-tracker service - the repo used live in Demo 1.
Pure stdlib, JSON storage, unit tests, consistent patterns to follow.

## Ticket #42 (the demo ticket - see TASKS.md)
Archive (not delete) completed tasks older than N days.

## Try the demo yourself
1. Lazy prompt: `add an archive endpoint` -> watch it invent fields and hard-delete.
2. Manager-grade prompt (in TASKS.md) -> tests first, patterns followed.

## Run
    python3 -m unittest discover -s tests -v
    python3 cli.py add "write the pilot plan"
    python3 cli.py list
