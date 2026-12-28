class Solution:
    def isValid(self, s: str) -> bool:
        if len(s) % 2 != 0:
            return False

        stack = []

        pairs = {
            ")": "(",
            "]": "[",
            "}": "{"
        }

        for c in s:
            if c in "([{":
                stack.append(c)
            else: 
                if not stack or stack.pop() != pairs[c]:
                    return False
            
        return len(stack) == 0
            