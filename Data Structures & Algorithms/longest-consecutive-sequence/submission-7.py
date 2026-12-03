class Solution:
    def longestConsecutive(self, nums: List[int]) -> int:
        numsSet = set(nums)
        currLen = 1
        maxLen = 0

        for num in numsSet:
            if num - 1 not in numsSet:
                curr = num
                currLen = 1
                while curr + 1 in numsSet:
                    curr += 1
                    currLen += 1
            maxLen = max(maxLen, currLen)
        
        return maxLen
        