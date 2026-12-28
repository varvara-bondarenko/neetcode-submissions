class Solution:
    def evalRPN(self, tokens: List[str]) -> int:
        operators = {'+', '-', '*', '/'}
        stack_track = []
        curr_eval = 0

        for token in tokens: 
            print("Token: ", token)
            if token in operators: 
                op1 = int(stack_track.pop())
                op2 = int(stack_track.pop())
                if token == '+':
                    curr_eval = op1 + op2 
                elif token == '-':
                    curr_eval = op2 - op1
                elif token == '*':
                    curr_eval = op2 * op1
                elif token == '/':
                    curr_eval = floor(op2 / op1)
                
                stack_track.append(curr_eval)

            else:             
                stack_track.append(token)

        return stack_track[-1]
