class Solution:
    def combinationSum(self, nums: List[int], target: int) -> List[List[int]]:
        nums.sort()
        def backtrack(ans, path, curSum, start):
            if curSum == target:
                ans.append(path)
                return
            
            for i in range(start, len(nums)):
                num = nums[i]
                if curSum + num <= target:
                    backtrack(ans, path + [num], curSum + num, i)
        ans = []
        backtrack(ans, [], 0, 0)
        return ans