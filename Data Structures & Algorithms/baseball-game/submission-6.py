class Solution:
    def calPoints(self, operations: List[str]) -> int:
        
        stack = []

        for op in operations:
            if op == "+":
                prev = stack.pop()
                total = prev + stack[-1]
                stack.append(prev)
                stack.append(total)
            elif op == "D":
                stack.append(2*stack[-1])
            elif op == "C":
                stack.pop()
            else:
                number = int(op)
                stack.append(int(op))
        
        total = 0
        for i in range(len(stack)):
            total += stack.pop()
        return total
            