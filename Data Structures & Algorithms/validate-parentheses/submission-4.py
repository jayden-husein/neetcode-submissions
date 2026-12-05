class Solution:
    def isValid(self, s: str) -> bool:
        valid = {'(': ')', '[':']', '{': '}'}
        stack = deque()
        for p in s:
            if p in valid:
                stack.append(p)
            elif stack and p == valid[stack[-1]]:
                close = stack.pop()
            else:
                return False

        return not stack