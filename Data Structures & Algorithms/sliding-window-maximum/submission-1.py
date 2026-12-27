from heapq import heappush, heappop
class Solution:
    def maxSlidingWindow(self, nums: List[int], k: int) -> List[int]:
        heap = []
        ans = []
        for i, num in enumerate(nums):
            heappush(heap, (-num, i))
            while heap and heap[0][1] <= i - k:
                heappop(heap)
            
            if i >= k - 1:
                ans.append(-heap[0][0])
        
        return ans

        # [9,10, 9,-7,-4,-8,2,-6]
        #  0, 1, 2, 3, 4, 5,6, 7