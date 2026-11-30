class Solution:
    def isValid(self, s: str) -> bool:
        open_brackets=['(','{','[']
        close_brackets=[')','}',']']
        d=dict(zip(close_brackets,open_brackets))
        if(s[0] in close_brackets or s[-1] in open_brackets):
            return False
        ind=0
        result=[]
        while(ind<len(s)):
            if(s[ind] in open_brackets):
                result.append(s[ind])
            else:
                need=d[s[ind]]
                if (len(result)>0 and result[-1]==need):
                    result.pop()
                else:
                    return False            
            ind+=1
        if(len(result)==0):
            return True
        else:
            return False        