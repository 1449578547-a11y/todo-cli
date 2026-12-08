# Todo CLI

A tiny command-line todo list with JSON persistence. Tasks are saved in
`todos.json` next to the script, so they survive between runs. Standard
library only — no installs needed.

## Run it

```bash
python3 todo.py add "Finish MLH project"
python3 todo.py list
python3 todo.py done 1
python3 todo.py remove 2
python3 todo.py clear
```

## Commands

- `add <text>` — add a task
- `list` — show open tasks (`list --all` also shows done ones)
- `done <number>` — mark a task done
- `remove <number>` — delete a task
- `clear` — delete all tasks (`clear --done-only` deletes only done ones)

Use `--file <path>` before the command to store tasks in a different file.

## Example

```bash
python3 todo.py add "Buy milk"
python3 todo.py add "Read chapter 3"
python3 todo.py list
# 1. [ ] Buy milk
# 2. [ ] Read chapter 3
python3 todo.py done 1
python3 todo.py list --all
# 1. [x] Buy milk
# 2. [ ] Read chapter 3
```
