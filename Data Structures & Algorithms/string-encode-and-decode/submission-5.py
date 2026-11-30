class Solution:
    def encode(self, strs: List[str]) -> str:
        res = ""
        for i in range(len(strs)):
            res += str(len(strs[i])) + "#" + strs[i]
        return res

    def decode(self, s: str) -> List[str]:
        start = 0
        end = 0
        res = []
        while end < len(s):
            if s[end] != "#":
                end += 1
            else:
                strLen = int(s[start: end])
                res.append(s[end + 1: end + 1 + strLen])
                start = end + 1 + strLen
                end = start
        
        return res