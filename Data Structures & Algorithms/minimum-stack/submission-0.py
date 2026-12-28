class MinStack:
    def __init__(self):
        self.stack = []
        self.min_stack = [float('inf')]

    def push(self, val: int) -> None:
        self.stack.append(val)
        if val < self.min_stack[len(self.stack) - 2]: 
            self.min_stack.append(val)

    def pop(self) -> None:
        self.stack.pop()

    def top(self) -> int:
        return self.stack.pop()

    def getMin(self) -> int:
        return self.min_stack[-1]
        

print(sys.getsizeof(float('inf')))
    


