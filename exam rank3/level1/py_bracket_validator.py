"""
Rank 03 · Level 1 · py_bracket_validator.py
Assignment: check that every opening bracket (), [] {} is closed in the right order.
Signature:  def bracket_validator(s: str) -> bool:

MEMORY: stack of openers; a closer must match the top. Valid iff stack ends empty.
"""

OPENERS = "([{"
MATCH = {")": "(", "]": "[", "}": "{"}


def bracket_validator(s: str) -> bool:
    stack = []
    for ch in s:
        if ch in OPENERS:
            stack.append(ch)
        elif ch in MATCH:                       # every other character is ignored
            if not stack or stack.pop() != MATCH[ch]:
                return False
    return not stack


if __name__ == "__main__":
    assert bracket_validator("()") is True
    assert bracket_validator("()[]{}") is True
    assert bracket_validator("(]") is False
    assert bracket_validator("([)]") is False
    assert bracket_validator("{[]}") is True
    assert bracket_validator("hello(world)") is True
    assert bracket_validator("((()") is False
    assert bracket_validator("") is True
    print("py_bracket_validator: all examples OK")

OPENERS = "([{"
MATCH = {")": "(", "]": "[","}": "{"}

def brack_validator(s: str) -> bool:
    stack = []
    for ch in s:
        if ch in OPENERS:
            stack.append(ch)
        elif ch in MATCH:
            if not stack or stack.pop() != MATCH[ch]:
                return False
    return not stack