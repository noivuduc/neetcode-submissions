class Solution:
    def maximumProfit(self, profit: List[int], weight: List[int], capacity: int) -> int:
        # profit  
        #     0 1 2 3 4 5 6 7 8 # capacity
        # 0   0
        # 1   0
        # 2   0
        # 3   0


        dp = [[0] * (capacity + 1) for _ in range(len(profit))]

        for i in range(1, capacity + 1):
            if weight[0] <= i:
                dp[0][i] = profit[0]
        
        for r in range(1, len(profit)):
            for c in range(1, capacity + 1):
                skip = dp[r - 1][c]
                include = 0
                if weight[r] <= c:
                    include = profit[r] + dp[r - 1][c - weight[r]]

                dp[r][c] = max(skip, include)
        
        return dp[len(profit) - 1][capacity]