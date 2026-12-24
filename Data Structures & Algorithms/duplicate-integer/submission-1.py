class Solution:
    def hasDuplicate(self, nums: List[int]) -> bool:
        umap = {}
        for i in nums:
            if i in umap:
                return True
            umap[i] = -1

        return False