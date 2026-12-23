class Solution:
    def minEatingSpeed(self, piles: List[int], h: int) -> int:
        minB = 1
        maxB = max(piles)
        result=maxB
        def countHours(v:int) -> int:
            totalHours = 0
            for p in piles:
                totalHours += (p + v - 1) // v
            return totalHours


        while minB<maxB:
              midVal=(minB + maxB) // 2
              hrs = countHours(midVal)
              if hrs <= h:
                result=min(result,midVal)
                maxB=midVal
              else:
                minB=midVal+1
        return result



