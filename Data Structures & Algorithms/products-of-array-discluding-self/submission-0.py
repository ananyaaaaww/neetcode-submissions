class Solution:
    def productExceptSelf(self, nums: List[int]) -> List[int]:
        n = len(nums)
        pre = [0] * n
        suf = [0] * n
        res = [0] * n
        pre[0] = suf[n - 1] = 1
        for i in range (1, len(nums)):
            pre[i] = (pre[i-1] * nums[i-1])
        
        for i in range (len(nums)-2, -1, -1):
            suf[i] = (suf[i+1] * nums[i+1])
        
        for i in range (0, len(nums)):
            res[i] = (pre[i] * suf[i])

        return res