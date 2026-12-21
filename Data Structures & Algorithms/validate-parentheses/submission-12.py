class Solution:
    def isValid(self, s: str) -> bool:
        d = {')': '(', ']': '[', '}': '{'}
        stack = deque()
        for p in s: 
            if p in d and stack and stack[-1] == d[p]: 
                stack.pop()
            else: 
                stack.append(p)

        return len(stack) == 0