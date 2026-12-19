
class Solution:
    def smallestSubsequence(self, s: str) -> str:
        n=len(s)
        result=[]
        taken=[False]*26
        lastindex=[0]*26
        for i in range(0,n):
            ch=s[i]
            lastindex[ord(ch) - ord('a')]=i
        for i in range(0,n):
            ch=s[i]
            idx = ord(ch) - ord('a')

            if taken[idx]==True:
                continue
            while (result and result[-1]>ch and lastindex[ord(result[-1]) - ord('a')] > i):

                removed=result.pop()
                taken[ord(removed) - ord('a')] = False

            result.append(ch)
            taken[idx]=True
        return "".join(result)
        
        