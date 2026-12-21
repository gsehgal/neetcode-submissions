class Solution:
    def carFleet(self, target: int, position: List[int], speed: List[int]) -> int:
        input=[]
        for i in range(len(position)):
            input.append((position[i],speed[i]))
        input.sort(reverse=True)
        timeTaken=[]
        for pos,sp in input:
            timeTaken.append((target-pos)/sp)
        result=1
        idx=1
        while idx<len(timeTaken):
            if timeTaken[idx]<=timeTaken[idx-1]:
                while idx<len(timeTaken) and timeTaken[idx]<=timeTaken[idx-1]:
                    timeTaken[idx]=timeTaken[idx-1]
                    idx+=1
            else:
                result+=1
                idx+=1
        return result
                   


                   
