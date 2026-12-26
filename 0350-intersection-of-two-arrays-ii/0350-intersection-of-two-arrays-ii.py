class Solution:
    def intersect(self, nums1: list[int], nums2: list[int]) -> list[int]:
        count = {}
        result = []

        for i in nums1:
            if i in count:
                count[i] += 1
            else:
                count[i] = 1
            
        for i in nums2:
            if i in count and count[i] > 0:
                result.append(i)
                count[i] -= 1
        
        return result
        
