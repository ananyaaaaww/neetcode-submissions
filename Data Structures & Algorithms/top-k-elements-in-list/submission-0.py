class Solution:
    def topKFrequent(self, nums: List[int], k: int) -> List[int]:
        umap = defaultdict(int)
        for i in range (0, len(nums)):
            umap[nums[i]] +=1
        sorted_items = sorted(umap.items(), key=lambda item: item[1], reverse=True)
        top_k_keys = [key for key, val in sorted_items[:k]]
        return top_k_keys

