class MyQueue:
    def __init__(self):
        self.in_stack = []  # stack for incoming elements
        self.out_stack = []  # stack for outgoing elements
    def push(self, x: int) -> None:
        self.in_stack.append(x)
    def _transfer(self) -> None:
        # move elements only when out_stack is empty
        while self.in_stack:
            self.out_stack.append(self.in_stack.pop())
    def pop(self) -> int:
        if not self.out_stack:
            self._transfer()
        return self.out_stack.pop()
    def peek(self) -> int:
        if not self.out_stack:
            self._transfer()
        return self.out_stack[-1]
    def empty(self) -> bool:
        return not self.in_stack and not self.out_stack
