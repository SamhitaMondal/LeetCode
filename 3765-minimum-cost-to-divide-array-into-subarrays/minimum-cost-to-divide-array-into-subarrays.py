class Solution:
    def minimumCost(self, nums: List[int], cost: List[int], k: int) -> int:

        n = len(nums)

        # Calculate prefix sums
        prefixNums = [0] * (n + 1)
        prefixCost = [0] * (n + 1)

        for i in range(n):
            prefixNums[i + 1] = prefixNums[i] + nums[i]
            prefixCost[i + 1] = prefixCost[i] + cost[i]

        # DP array
        dp = [float('inf')] * (n + 1)

        dp[0] = 0

        # Try every possible ending position
        for i in range(1, n + 1):

            # Try every possible starting position
            for j in range(i):

                current = (
                    dp[j]
                    + prefixNums[i] * (prefixCost[i] - prefixCost[j])
                    + k * (prefixCost[n] - prefixCost[j])
                )

                dp[i] = min(dp[i], current)

        return dp[n]
        