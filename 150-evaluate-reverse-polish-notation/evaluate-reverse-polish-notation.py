class Solution:
    def evalRPN(self, tokens: list[str]) -> int:
        st=[]
        for ch in tokens:
            if ch not in['+','-','*','/']:
                st.append(int(ch))
            else:
                b=st.pop()
                a=st.pop()
                if ch =='+':
                    val=a+b
                elif ch =='-':
                    val=a-b
                elif ch =='*':
                    val=a*b
                else:
                    val=int(a/b)
                st.append(val)
        return st[-1]



        