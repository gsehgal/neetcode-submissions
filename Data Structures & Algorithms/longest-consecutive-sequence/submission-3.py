class Solution:
    def longestConsecutive(self, nums: List[int]) -> int:
        seq = set(nums)
        maxLen=0
        for num in seq:
            l=1
            if num-1 not in seq:
               v = num+1
               while v in seq:
                l+=1
                v=v+1
                
               maxLen=max(maxLen,l)


        return maxLen
                



        