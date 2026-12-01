class Solution:
    def productExceptSelf(self, nums: List[int]) -> List[int]:
        n = len(nums)
        preSum = [0] * n
        suffSum = [0] * n

        preSum[0] = 1
        for i in range(1, len(nums)):
            preSum[i] = preSum[i - 1] * nums[i - 1]

        t = 1
        suffSum[len(suffSum) - 1] = 1
        for i in range(len(suffSum) - 2, -1, -1):
            suffSum[i] = suffSum[i + 1] * nums[i + 1]
            
        return [preSum[i] * suffSum[i] for i in range(n)]