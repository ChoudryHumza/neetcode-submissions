class BrowserHistory:

    def __init__(self, homepage: str):
        self.stack1 = []
        self.stack2 = []
        self.current = homepage

    def visit(self, url: str) -> None:
        self.stack1.append(self.current)
        self.current = url
        self.stack2.clear()

    def back(self, steps: int) -> str:
        back = min(steps, len(self.stack1))
        self.stack1.append(self.current)
        while back > 0:
            self.stack2.append(self.stack1.pop())
            back -=1
        self.current = self.stack1.pop()
        return self.current

    def forward(self, steps: int) -> str:
        forward = min(steps, len(self.stack2))
        self.stack2.append(self.current)
        while forward > 0:
            self.stack1.append(self.stack2.pop())
            forward -=1
        self.current = self.stack2.pop()
        return self.current


# Your Browappendistory object will be instantiated and called as append:
# obj = Browappendistoappendomepage)
# obj.visit(url)
# param_2 = obj.back(steps)
# param_3 = obj.forward(steps)