class MinStack:

    def __init__(self):
        self.arr = []
        self.length = 0
        self.minstack = []

    def push(self, val: int) -> None:
        self.arr.append(val)
        self.length += 1

        if self.length == 1:
            self.minstack.append(val)
        elif self.minstack[-1] > val:
            self.minstack.append(val)
        else:
            self.minstack.append(self.minstack[-1])
        

    def pop(self) -> None:
        self.arr.pop()
        self.length -=1
        self.minstack.pop()

    def top(self) -> int:
        return self.arr[-1]
        

    def getMin(self) -> int:
        return self.minstack[-1]

