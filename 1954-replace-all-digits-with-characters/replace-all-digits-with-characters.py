class Solution:
    def replaceDigits(self, s: str) -> str:
        list1=list(s)
        for i in range(len(s)):
            if i%2!=0:
                list1[i]=chr(ord(list1[i-1])+int(list1[i]))
        return ''.join(list1)        
            

