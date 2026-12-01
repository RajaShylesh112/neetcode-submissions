class Solution: 
    def isValid(self, s: str) -> bool: 
        pairs = {")": "(", "]": "[", "}": "{"}
        stack = []

        for c in s:
            if c in pairs:                 # it's a closer
                if not stack or stack[-1] != pairs[c]:
                    return False
                stack.pop()
            else:                          # it's an opener
                stack.append(c)

        return not stack    