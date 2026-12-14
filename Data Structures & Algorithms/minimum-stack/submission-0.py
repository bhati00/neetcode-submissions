from collections import deque
class MinStack:

    def __init__(self):
        self.stack = []
        self.deque = deque()
        self.count = -1

    def push(self, val: int) -> None:
        self.stack.append(val)
        self.count += 1
        if self.deque:
            if self.stack[self.deque[0]] < val:
                self.deque.append(self.count)
            else:
                self.deque.appendleft(self.count)
        else:
            self.deque.append(self.count)

    def pop(self) -> None:
        while self.deque and self.deque[0] >= self.count:
            self.deque.popleft()
        while self.deque and self.deque[-1] >= self.count:
            self.deque.pop()
        self.stack.pop()
        self.count -= 1

    def top(self) -> int:
        return self.stack[-1]

    def getMin(self) -> int:
        if self.deque:
            return self.stack[self.deque[0]]
        return -1
        
