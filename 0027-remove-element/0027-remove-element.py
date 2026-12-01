class Solution:
    def removeElement(self, nums: list[int], val: int) -> int:
        k = 0
        for i,v in enumerate(nums):
            if v == val:
                continue
            else:
                nums[k] = v
                k += 1
        return k

