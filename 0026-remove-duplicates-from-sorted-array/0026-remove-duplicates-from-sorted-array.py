class Solution:
    def removeDuplicates(self, nums: list[int]) -> int:
        k = 1
        first = nums[0]
        for i,v in enumerate(nums):
            if first != v:
                nums[k] = v
                first = v
                k += 1
        return k
            