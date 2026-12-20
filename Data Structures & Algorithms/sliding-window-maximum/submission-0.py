class Solution:
    def maxSlidingWindow(self, nums: List[int], k: int) -> List[int]:
        max_heap = []
        for i in range(k):
            heapq.heappush(max_heap,(-nums[i],i))
        result=[]
        left = 0
        right = k
        val,_ = max_heap[0]
        result.append(-val)
        while right<len(nums):
            heapq.heappush(max_heap,(-nums[right],right))
            right+=1
            left+=1
            idx = max_heap[0][1]
            while idx < left:
                heapq.heappop(max_heap)
                idx = max_heap[0][1]
            val,_ = max_heap[0]
            result.append(-val)
        return result


            



        