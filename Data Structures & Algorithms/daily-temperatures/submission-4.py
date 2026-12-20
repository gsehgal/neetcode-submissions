class Solution:
    def dailyTemperatures(self, temperatures: List[int]) -> List[int]:
        result = [0]*len(temperatures)
        right = len(temperatures)-1
        stack=[]
        stack.append((temperatures[right],right))
        right-=1        
        while right>=0:
            #print(stack)
            #print("right: "+str(right))
            while len(stack)>0 and temperatures[right]>=stack[-1][0]:
                stack.pop()
            if len(stack)>0:
                result[right]=stack[-1][1]-right
            stack.append((temperatures[right],right))
            right-=1
        return result                        