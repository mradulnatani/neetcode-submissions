class Solution:
    def longestCommonPrefix(self, strs: List[str]) -> str:
        res = ""
        min_len = len(strs[0])
        for i in range(len(strs)):
            min_len = min(min_len,len(strs[i]))
        
        for i in range(min_len):
            char = strs[0][i]
            for s in strs:
                if s[i] != char:
                    return res
            res += char
        
        return res
