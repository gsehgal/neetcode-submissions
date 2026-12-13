class Solution:
    def minWindow(self, s: str, t: str) -> str:
        matchCount=0
        minLen=len(s)
        left=0
        right=0
        tfreq={}
        result=""
        for i in range(len(t)):
            if t[i] not in tfreq:
                tfreq[t[i]]=1
            else:
                tfreq[t[i]]+=1
        sfreq={}
        while left<len(s) and s[left] not in tfreq:
            left+=1
        right=left

        while right < len(s):
            if s[right] in tfreq:
                if s[right] not in sfreq:
                    sfreq[s[right]]=1
                else:
                    sfreq[s[right]]+=1
                if sfreq[s[right]] == tfreq[s[right]]:
                    matchCount+=1
                elif sfreq[s[right]] > tfreq[s[left]]:
                    while left<right and sfreq[s[left]] > tfreq[s[left]]:
                        sfreq[s[left]]-=1
                        left+=1
                        while left < right and s[left] not in sfreq:
                            left+=1
                if matchCount==len(tfreq):
                    strLen = right-left+1
                    if strLen <= minLen:
                        result=s[left:right+1]
                        minLen=strLen
            right+=1
        return result

            