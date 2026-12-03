class Solution:
    def evalRPN(self, tokens: List[str]) -> int:

        #input is a stirng of tokens in which we have to in order make calulatoins 

        '''
        the stack will hold the numbers that need to be calculated and once we hit a string an arithimic expression 
        then we will pop from the stack and then add onto that stack to calcualte 
        '''

        stack = []



        for exp in tokens:
            if exp == "+":
                stack.append(stack.pop() + stack.pop())
            elif exp == "-":
                second = stack.pop()
                first = stack.pop()
                stack.append(first - second)
            elif exp == "*":
                stack.append(stack.pop() * stack.pop())
            elif exp == "/":
                second = stack.pop()
                first = stack.pop()
                stack.append(int(first/ second))
            else:
                stack.append(int(exp))
        
        return stack[-1]

        