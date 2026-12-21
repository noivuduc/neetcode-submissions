class Solution:
    def isValid(self, s: str) -> bool:
        stack = []
        pair = {
            ')': '(',
            '}': '{',
            ']': '['
        }
        for c in s:
            if c in '({[':
                stack.append(c)
            elif len(stack) == 0 or stack[-1] != pair[c]:
                return False
            else:
                stack.pop()
        
        return len(stack) == 0