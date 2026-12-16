class MinStack:
    def __init__(self):
        # main stack for values
        self.stack = []
        # auxiliary stack to keep current minimum at each depth
        self.min_stack = []

    def push(self, val: int) -> None:
        self.stack.append(val)
        # if min_stack empty, current min is val; otherwise compare with previous min
        if not self.min_stack:
            self.min_stack.append(val)
        else:
            self.min_stack.append(min(val, self.min_stack[-1]))

    def pop(self) -> None:
        # guaranteed non‑empty by problem statement
        self.stack.pop()
        self.min_stack.pop()

    def top(self) -> int:
        return self.stack[-1]

    def getMin(self) -> int:
        return self.min_stack[-1]
