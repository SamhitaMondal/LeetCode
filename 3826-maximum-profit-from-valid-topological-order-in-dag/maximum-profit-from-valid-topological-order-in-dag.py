class Solution:
    def maxProfit(self, n: int, edges: List[List[int]], score: List[int]) -> int:
        from typing import List

class Solution:
    def maxProfit(self, n: int, edges: List[List[int]],
                  score: List[int]) -> int:

        if not edges:
            return sum(i * s for i, s in enumerate(sorted(score), 1))

        need = [0] * n

        for u, v in edges:
            need[v] |= 1 << u

        full = (1 << n) - 1
        dp = [None] * (1 << n)
        dp[0] = 0

        for mask in range(full):
            if dp[mask] is None:
                continue

            pos = mask.bit_count() + 1

            for v in range(n):
                bit = 1 << v

                if mask & bit or (mask & need[v]) != need[v]:
                    continue

                nxt = mask | bit
                profit = dp[mask] + score[v] * pos

                if dp[nxt] is None or profit > dp[nxt]:
                    dp[nxt] = profit

        return dp[full]