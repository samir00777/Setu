"""safe_mode.py - ask for confirmation before dangerous actions.

Standalone file. Run it with:  python safe_mode.py
level_of("delete_file")                 -> 'safe', 'medium' or 'dangerous'
confirm_action("delete_file", "Delete report.docx?")   -> True only if the user agrees
   safe       -> runs without asking
   medium     -> asks only when safe mode is 'strict'
   dangerous  -> ALWAYS asks (type yes), unless safe mode is 'off'
set_safe_mode("normal" | "strict" | "off")
If nobody can answer (no console), the answer is No.
"""
import sys

DANGEROUS = {"delete_file", "shutdown_pc", "restart_pc", "kill", "close_window", "format_disk"}
MEDIUM = {"send_message", "type_text", "paste_text", "set_text", "write_file", "move_file", "rename_file"}

_mode = "normal"


def set_safe_mode(mode):
    global _mode
    if mode not in ("normal", "strict", "off"):
        raise ValueError("mode must be 'normal', 'strict' or 'off'")
    _mode = mode


def level_of(action):
    if action in DANGEROUS:
        return "dangerous"
    if action in MEDIUM:
        return "medium"
    return "safe"


def confirm_action(action, question=None):
    level = level_of(action)
    if _mode == "off" or level == "safe" or (level == "medium" and _mode != "strict"):
        return True
    if not sys.stdin or not sys.stdin.isatty():
        return False
    try:
        answer = input("[%s] %s (yes/no): " % (level.upper(), question or "Run %s?" % action))
    except (EOFError, KeyboardInterrupt):
        return False
    return answer.strip().lower() in ("y", "yes")


if __name__ == "__main__":
    print("level of delete_file:", level_of("delete_file"))
    print("allowed:", confirm_action("delete_file", "Delete report.docx?"))
