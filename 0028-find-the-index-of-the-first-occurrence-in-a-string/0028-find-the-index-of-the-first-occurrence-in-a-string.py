class Solution:
    def strStr(self, haystack: str, needle: str) -> int:
        for i in range(len(haystack)):
            for j in range(len(needle)):
                if i + j >= len(haystack):
                    break

                if haystack[i + j] != needle[j]:
                    break
            else:
                return i
        return -1