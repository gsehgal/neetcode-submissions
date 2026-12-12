class Solution:
    def characterReplacement(self, s: str, k: int) -> int:
        occur = {}
        left = 0
        right = 0
        maxOccur=0
        maxLen =0
        while right < len(s):
            if s[right] not in occur:
                occur[s[right]]=1
            else:
                occur[s[right]]+=1
            maxOccur = max(maxOccur,occur[s[right]])
            count = (right-left+1) - maxOccur
            if count>k:
                occur[s[left]]-=1
                left += 1
            
            maxLen = max(maxLen,right-left+1)
            right+=1
        return maxLen