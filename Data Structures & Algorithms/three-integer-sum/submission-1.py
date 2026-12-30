class Solution:
    def threeSum(self, nums: List[int]) -> List[List[int]]:
        nums.sort()
        res = []
        for n in range (0, len(nums)):
            if nums[n] > 0:
                break
            if (n!=0 and nums[n-1] == nums[n]):
                continue
            i = n+1
            j = len(nums) - 1
            while i < j:
                if (nums[i] + nums[j] == -nums[n]):
                    res.append([nums[i],nums[j],nums[n]])
                    i = i+1
                    j = j-1
                    while nums[i] == nums[i-1] and i < j:
                        i += 1
                elif (nums[i] + nums[j] < -nums[n]):
                    i = i+1
                else:
                    j = j-1
        return res
            