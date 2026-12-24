class Solution:
    def longestCommonPrefix(self, strs: List[str]) -> str:
        prefix = ""
        shortest = min(strs, key=len, default="")
        for i in range (0, len(shortest)):
            curr = strs[0][i]
            for j in range (1, len(strs)):
                if strs[j][i] != curr:
                    return prefix
            prefix+=curr
        return prefix