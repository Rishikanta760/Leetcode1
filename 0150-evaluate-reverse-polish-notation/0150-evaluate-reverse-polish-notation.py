class Solution(object):
    def evalRPN(self, tokens):
        """
        :type tokens: List[str]
        :rtype: int
        """
        stack=[]
        for i in range(len(tokens)):
            if tokens[i] not in {"+","-","*","/"}:
                stack.append(int(tokens[i]))
            elif tokens[i]=="+":
                a=stack.pop()
                b=stack.pop()
                c=b+a
                stack.append(c)
            elif tokens[i]=="-":

                a=stack.pop()
                b=stack.pop()
                c=b-a
                stack.append(c)
            elif tokens[i]=="*":
                
                a=stack.pop()
                b=stack.pop()
                c=b*a
                stack.append(c)
            elif tokens[i]=="/":
               
                a=stack.pop()
                b=stack.pop()
                c=int(float(b)/a)
                stack.append(c)
        
        return stack[0]
            