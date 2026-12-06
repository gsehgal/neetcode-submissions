class Solution:
    def lengthOfLongestSubstring(self, s: str) -> int:
        lenStr = 1
        seen = dict()
        left=0
        maxLen=0
        for i in range(len(s)):
            if s[i] in seen:
                    left = max(left,seen[s[i]] + 1)
            maxLen=max(maxLen,i-left+1)
            seen[s[i]]=i
        return maxLen
        