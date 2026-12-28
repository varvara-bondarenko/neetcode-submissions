class Solution:
    def evalRPN(self, tokens: List[str]) -> int:
        if len(tokens) == 1: 
            return int(tokens[-1])
            
        operators = {'+', '-', '*', '/'}
        stack_track = []
        curr_eval = 0

        for token in tokens: 
            if token == "+":
                stack_track.append(int(stack.pop()) + int(stack.pop()))
            elif token == "-":
                op1, op2 = int(stack.pop()), int(stack.pop())
                stack_track.append(op2 - op1)
            elif token == "*":
                stack_track.append(int(stack.pop()) * int(stack.pop()))
            elif token == "/":
                op1, op2 = int(stack.pop()), float(stack.pop())
                stack_track.append(int(op2 / op1))
        
            else:             
                stack_track.append(token)

        return int(stack_track[-1])
