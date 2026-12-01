class Solution:
    def longestCommonPrefix(self, strs: list[str]) -> str:
        word = ""
        for i in range(len(strs[0])):
            for j in range(len(strs)):
                if i >= len(strs[j]):
                    return word
                if strs[j][i] != strs[0][i]:
                    return word
            word += strs[0][i]
        return word