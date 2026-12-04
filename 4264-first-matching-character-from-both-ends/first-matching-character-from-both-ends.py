class Solution:
    def firstMatchingIndex(self, s: str) -> int:
        n=len(s)
        m=n//2
        for i in range(0,m+1):
            if s[i]==s[n-i-1]:
                return i
        return -1        