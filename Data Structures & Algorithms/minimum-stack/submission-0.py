class MinStack:

    def __init__(self):
        self.st = []
        self.min_prev = []

    def push(self, val: int) -> None:
        self.st.append(val)
        if self.min_prev:
            self.min_prev.append(min(val, self.min_prev[-1]))
            return
        self.min_prev.append(val)

    def pop(self) -> None:
        self.min_prev.pop()
        self.st.pop()


    def top(self) -> int:
        return self.st[-1]

    def getMin(self) -> int:
        return self.min_prev[-1]
