class Solution:
    def arrayChange(self, nums: List[int], operations: List[List[int]]) -> List[int]:

        pos = {}

        for i in range(len(nums)):
            pos[nums[i]] = i

        for x, y in operations:
            idx = pos[x]

            nums[idx] = y

            del pos[x]

            pos[y] = idx

        return nums
        