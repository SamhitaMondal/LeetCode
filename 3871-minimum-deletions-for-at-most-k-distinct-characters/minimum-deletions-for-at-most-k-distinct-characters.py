class Solution:
    def minDeletion(self, s: str, k: int) -> int:
        freq={}
        for ch in s:
            if ch in freq:
                freq[ch]+=1
            else:
                freq[ch]=1
        values=sorted(freq.values())
        ans=0
        while len(values)>k:
            ans+=values.pop(0)
        return ans
                    