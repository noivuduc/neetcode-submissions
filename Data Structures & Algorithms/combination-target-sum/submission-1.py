class Solution:
    def combinationSum(self, nums: List[int], target: int) -> List[List[int]]:
        nums.sort()
        ans = []
        path = []
        def backtrack(cur_sum, start):
            if cur_sum == target:
                ans.append(path.copy())
                return
            
            for i in range(start, len(nums)):
                num = nums[i]
                if cur_sum + num <= target:
                    path.append(num)
                    backtrack(cur_sum + num, i)
                    path.pop()
        backtrack(0, 0)

        return ans