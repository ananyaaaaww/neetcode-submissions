class Solution:
    def groupAnagrams(self, strs: List[str]) -> List[List[str]]:
        ans = defaultdict(list)
        for i in range (0, len(strs)):
            key = "".join(sorted(strs[i]))
            ans[key].append(strs[i])
        
        return list(ans.values())