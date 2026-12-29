class Solution:
    def evalRPN(self, tokens: List[str]) -> int:
        stack=[]
        for i in tokens:
            if i=='+' or i=='-' or i=='*' or i=='/':
                b=int(stack.pop())
                a=int(stack.pop())

                if i=='+':
                    stack.append(a+b)

                elif  i=='-':
                    stack.append(a-b)
                    
                elif i=='*':
                    stack.append(a*b)
                    
                else:
                    stack.append(a/b)
                    

            else:
                stack.append(int(i))

        return int(stack[-1])
                