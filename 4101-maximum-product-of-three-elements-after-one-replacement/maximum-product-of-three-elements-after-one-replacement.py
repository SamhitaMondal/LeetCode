class Solution:
    def maxProduct(self, nums: List[int]) -> int:
        nums.sort(key=abs)
        return 100000*abs(nums[-1])*abs(nums[-2])