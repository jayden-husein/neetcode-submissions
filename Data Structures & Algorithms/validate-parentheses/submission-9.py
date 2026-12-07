class Solution:
    def isValid(self, s: str) -> bool:
        dic = {'(': ')', '[': ']', '{': '}'}
        stack = []
        for p in s: 
            if p in dic:
                stack.append(p)
            elif stack:
                open = stack.pop()
                if p == dic[open]:
                    continue
                else:
                    return False
            else:
                return False
        return len(stack) == 0