class Solution:
    def search(self, nums: List[int], target: int) -> int:
        left=0
        right=len(nums)-1
        while left <= right:
            mid = (left+right) // 2
#            print("mid "+str(mid))
#            print("left "+str(left))
#            print("right "+str(right))
            if target == nums[mid]:
                return mid
            elif nums[mid] <= nums[right]:
                if target>nums[mid] and target<=nums[right]:
                    left=mid+1
                else:
                    right=mid-1
            elif target>=nums[left] and target<nums[mid]:
                right=mid-1 
            else:
                left=mid+1
        return -1
