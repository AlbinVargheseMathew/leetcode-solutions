class Solution:
    def intersection(self, nums1: list[int], nums2: list[int]) -> list[int]:

        one = set(nums1)
        two = set(nums2)

        result = one & two

        test = set(result)
        test1 = list(test)
        
        return test1
        