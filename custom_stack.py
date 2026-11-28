
def is_valid_parentheses(s: str) -> bool:
    """
    Return True if the string contains valid, balanced parentheses.
    Only (), {}, and [] are considered valid.
    """
    stack = []

    pairs = {
        ")": "(",
        "}": "{",
        "]": "[",
    }

    for char in s:
        # Push opening brackets onto the stack.
        if char in "({[":
            stack.append(char)

        # Match closing brackets against the top of the stack.
        elif char in pairs:
            if not stack or stack[-1] != pairs[char]:
                return False

            stack.pop()

        else:
            return False

    # Every opening bracket must have been matched.
    return len(stack) == 0
