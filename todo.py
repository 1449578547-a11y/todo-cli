#!/usr/bin/env python3
"""Tiny todo-list CLI with JSON persistence.

Tasks are stored in todos.json next to this script (or in the file given
with --file). Standard library only.

Usage:
    python3 todo.py add "Buy milk"
    python3 todo.py list
    python3 todo.py done 1
    python3 todo.py remove 2
    python3 todo.py clear
"""

import argparse
import json
import os
import sys

DEFAULT_FILE = os.path.join(
    os.path.dirname(os.path.abspath(__file__)), "todos.json"
)


def load_tasks(path):
    if not os.path.exists(path):
        return []
    try:
        with open(path, "r", encoding="utf-8") as f:
            data = json.load(f)
    except (json.JSONDecodeError, OSError) as exc:
        print(f"Could not read {path}: {exc}", file=sys.stderr)
        sys.exit(1)
    if not isinstance(data, list):
        print(f"{path} does not contain a task list.", file=sys.stderr)
        sys.exit(1)
    return data


def save_tasks(path, tasks):
    with open(path, "w", encoding="utf-8") as f:
        json.dump(tasks, f, indent=2, ensure_ascii=False)
        f.write("\n")


def parse_index(text, tasks):
    """Turn a 1-based number from the user into a 0-based list index."""
    try:
        number = int(text)
    except ValueError:
        print(f"'{text}' is not a number.", file=sys.stderr)
        sys.exit(1)
    if number < 1 or number > len(tasks):
        print(f"No task #{number} (there are {len(tasks)}).", file=sys.stderr)
        sys.exit(1)
    return number - 1


def cmd_add(args):
    tasks = load_tasks(args.file)
    tasks.append({"text": " ".join(args.text), "done": False})
    save_tasks(args.file, tasks)
    print(f"Added #{len(tasks)}: {' '.join(args.text)}")


def cmd_list(args):
    tasks = load_tasks(args.file)
    if not tasks:
        print("No tasks yet. Add one with: python3 todo.py add \"Buy milk\"")
        return
    for i, task in enumerate(tasks, start=1):
        mark = "x" if task["done"] else " "
        if task["done"] and not args.all:
            continue
        print(f"{i}. [{mark}] {task['text']}")
    if not args.all and any(t["done"] for t in tasks):
        print("(Done tasks hidden — use 'list --all' to see them.)")


def cmd_done(args):
    tasks = load_tasks(args.file)
    index = parse_index(args.number, tasks)
    tasks[index]["done"] = True
    save_tasks(args.file, tasks)
    print(f"Done: {tasks[index]['text']}")


def cmd_remove(args):
    tasks = load_tasks(args.file)
    index = parse_index(args.number, tasks)
    removed = tasks.pop(index)
    save_tasks(args.file, tasks)
    print(f"Removed: {removed['text']}")


def cmd_clear(args):
    tasks = load_tasks(args.file)
    if not tasks:
        print("Nothing to clear.")
        return
    if args.done_only:
        kept = [t for t in tasks if not t["done"]]
        removed = len(tasks) - len(kept)
        save_tasks(args.file, kept)
        print(f"Cleared {removed} done task(s).")
    else:
        save_tasks(args.file, [])
        print(f"Cleared all {len(tasks)} task(s).")


def main():
    parser = argparse.ArgumentParser(description="Tiny todo-list CLI.")
    parser.add_argument(
        "--file", default=DEFAULT_FILE,
        help="task file (default: todos.json next to this script)",
    )
    sub = parser.add_subparsers(dest="command", required=True)

    p_add = sub.add_parser("add", help="add a task")
    p_add.add_argument("text", nargs="+", help="task text")
    p_add.set_defaults(func=cmd_add)

    p_list = sub.add_parser("list", help="list tasks")
    p_list.add_argument("--all", action="store_true",
                        help="also show done tasks")
    p_list.set_defaults(func=cmd_list)

    p_done = sub.add_parser("done", help="mark a task done")
    p_done.add_argument("number", help="task number from 'list'")
    p_done.set_defaults(func=cmd_done)

    p_remove = sub.add_parser("remove", help="delete a task")
    p_remove.add_argument("number", help="task number from 'list'")
    p_remove.set_defaults(func=cmd_remove)

    p_clear = sub.add_parser("clear", help="delete tasks")
    p_clear.add_argument("--done-only", action="store_true",
                         help="only delete tasks marked done")
    p_clear.set_defaults(func=cmd_clear)

    args = parser.parse_args()
    args.func(args)


if __name__ == "__main__":
    main()
