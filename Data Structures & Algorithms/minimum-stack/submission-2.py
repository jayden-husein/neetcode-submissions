class MinStack:

    def __init__(self):
        self.stack = []
        self.mins = deque()

    def push(self, val: int) -> None:
        self.stack.append(val)
        if not self.mins or self.mins[-1] >= val:
            self.mins.append(val)
        

    def pop(self) -> None:
        old = self.stack.pop()
        if old == self.mins[-1]:
            self.mins.pop()
        

    def top(self) -> int:
        return self.stack[-1]

    def getMin(self) -> int:
        return self.mins[-1]
