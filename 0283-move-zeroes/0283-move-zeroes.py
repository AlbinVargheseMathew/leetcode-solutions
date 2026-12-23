class Solution:
    def moveZeroes(self, nums: list[int]) -> None:
        """
        Do not return anything, modify nums in-place instead.
        """
        counts = nums.count(0)

        while 0 in nums:
            nums.remove(0)

        for i in range(counts):
            nums.append(0)