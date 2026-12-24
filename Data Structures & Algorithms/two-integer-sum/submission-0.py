class Solution:
    def twoSum(self, nums: List[int], target: int) -> List[int]:
        umap = {}
        for i in range (0, len(nums)):
            if target - nums[i] in umap:
                return [umap[target - nums[i]], i]
            umap[nums[i]] = i