class Solution:
    def isValid(self, s: str) -> bool:
        dic = {'(': ')', '[': ']', '{': '}'}
        stack = []
        for p in s: 
            if p in dic:
                stack.append(p)
            elif stack and p == dic[stack[-1]]:
                open = stack.pop()
            else:
                return False
        return len(stack) == 0