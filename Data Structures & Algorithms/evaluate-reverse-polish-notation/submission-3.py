class Solution:
    def evalRPN(self, tokens: List[str]) -> int:
        if len(tokens) <= 1: 
            return tokens
        operators = {'+', '-', '*', '/'}
        stack_track = []
        curr_eval = 0

        for token in tokens: 
            print("Token: ", token)
            if token in operators: 
                op1 = int(stack_track.pop())
                op2 = int(stack_track.pop())
                print("op1: ", op1)
                print("op2: ", op2)
                if token == '+':
                    curr_eval = op1 + op2 
                elif token == '-':
                    curr_eval = op2 - op1
                elif token == '*':
                    curr_eval = op2 * op1
                elif token == '/':
                    curr_eval = math.floor(abs(op2 / op1))
                
                stack_track.append(curr_eval)
                print("Curr_eval: ", curr_eval)
                print("stack_track: ", stack_track)

            else:             
                stack_track.append(token)
                print("stack_track: ", stack_track)

        return stack_track[-1]
