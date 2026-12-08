class Solution:
    def isValid(self, s: str) -> bool:
        stack = []
        pairs = {')': '(', '}': '{', ']': '['}

        for char in s:
            # Keep opening brackets in the stack until we find their closing bracket
            if char in "({[":
                stack.append(char)
            else:
                # If there is no opening bracket or it doesn't match, the string is invalid
                if not stack or stack[-1] != pairs[char]:
                    return False

                # Remove the opening bracket because we found its match
                stack.pop()

        # If anything is left in the stack, it means a bracket was never closed
        return len(stack) == 0

# Time Complexity: O(n) - We check each character once.
# Space Complexity: O(n) - In the worst case, all characters go into the stack.
# - Whenever we see an opening bracket, push it into the stack.
# - Whenever we see a closing bracket, check the last opening bracket.
# - If they don't match, return False.
# - If the stack is empty when a closing bracket appears, return False.
# - At the end, the stack should be empty.