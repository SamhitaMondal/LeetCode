class Solution:
    def longestArithmetic(self, nums: List[int]) -> int:

        n = len(nums)

        L = [1] + [2] * (n - 1)
        R = L[::-1]

        # Calculate longest arithmetic subarray ending at i
        for i in range(2, n):
            if nums[i] - nums[i-1] == nums[i-1] - nums[i-2]:
                L[i] = L[i-1] + 1

        # Calculate longest arithmetic subarray starting at i
        for i in range(n-3, -1, -1):
            if nums[i+1] - nums[i] == nums[i+2] - nums[i+1]:
                R[i] = R[i+1] + 1

        ans = max(L[n-2], R[1]) + 1

        # Try changing every middle element
        for i in range(1, n-1):

            d, m = divmod(nums[i+1] - nums[i-1], 2)

            c = max(L[i-1], R[i+1]) + 1

            if m == 0:

                a = L[i-1] if i > 1 and nums[i-1] - nums[i-2] == d else 1

                b = R[i+1] if i+2 < n and nums[i+2] - nums[i+1] == d else 1

                c = max(c, a + b + 1)

            ans = max(ans, c)

        return ans
        