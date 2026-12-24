class Solution:
    def majorityElement(self, nums: List[int]) -> int:
        umap = defaultdict(int)
        max_val = float('-inf')
        max = 0
        for i in nums:
            umap[i] += 1
        for key, value in umap.items():
            if value > max_val:
                max_val = value
                max = key
        return max
        
    