class Solution:
    def findMin(self, nums: List[int]) -> int:
        left = 0
        right = len(nums)-1
        minVal = 1000
        while left <= right:
            mid = left + (right - left) // 2
            minVal=min(minVal,nums[mid])
#            print("Minval "+str(minVal))
#            print("left "+str(left))
#            print("right "+str(right))
#            print("mid: "+str(mid))
            if nums[mid]<nums[right]:
                right=mid-1
            else:
                left=mid+1
        return minVal
                