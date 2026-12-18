
class Solution:
    def removeKdigits(self, num: str, k: int) -> str:
        st = []

        for ch in num:
            while k>0 and st and st[-1]>ch:
                st.pop()
                k-=1
            st.append(ch)
        st=st[:len(st)-k]
        start=0
        while start<len(st) and st[start]=='0':
            start+=1
        ans=''.join(st[start:])
        return ans if ans else '0'
