class MyStack:
    from collections import deque
    def __init__(self):
        self.deque=deque()

    def push(self, x: int) -> None:
        self.deque.append(x)

    def pop(self) -> int:
       a=self.deque.pop()
       return a

    def top(self) -> int:
        return self.deque[-1]

    def empty(self) -> bool:
        return True if not self.deque else False


# Your MyStack object will be instantiated and called as such:
# obj = MyStack()
# obj.push(x)
# param_2 = obj.pop()
# param_3 = obj.top()
# param_4 = obj.empty()