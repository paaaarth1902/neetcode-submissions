class Solution:
    def longestConsecutive(self, nums: List[int]) -> int:
        numsSet = set(nums)
        maxLen = 0

        for num in numsSet:
            if num - 1 not in numsSet:
                len1 = 1
                curr = num
                while curr + 1 in numsSet:
                    curr += 1
                    len1 += 1
                maxLen = max(maxLen, len1)
        
        return maxLen