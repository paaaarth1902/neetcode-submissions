class Solution:

    def encode(self, strs: List[str]) -> str:
        res = ""
        for string in strs:
            res += str(len(string)) + "#" + string
        
        return res

    def decode(self, s: str) -> List[str]:
        end = 0
        start = 0
        resList = []

        while end < len(s):
            if s[end] != "#":
                end += 1
            else:
                lenStr = int(s[start:end])
                resList.append(s[end + 1 : end + 1 + lenStr])
                start = end + 1 + lenStr
                end = start
        
        return resList
