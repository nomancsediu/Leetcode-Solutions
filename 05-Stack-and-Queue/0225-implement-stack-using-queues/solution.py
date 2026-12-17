class MyStack:
    def __init__(self):
        from collections import deque
        self.q1 = deque()  # primary queue holding stack order
        self.q2 = deque()  # temporary buffer for push

    def push(self, x: int) -> None:
        # enqueue new element into q2
        self.q2.append(x)
        # move all existing elements from q1 to q2
        while self.q1:
            self.q2.append(self.q1.popleft())
        # swap q1 and q2 so q1 always has the current stack
        self.q1, self.q2 = self.q2, self.q1

    def pop(self) -> int:
        # front of q1 is the top of the stack
        return self.q1.popleft()

    def top(self) -> int:
        return self.q1[0]

    def empty(self) -> bool:
        return not self.q1
