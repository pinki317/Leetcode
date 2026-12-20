class Solution:
    def minRemoveToMakeValid(self, s: str) -> str:
        st=[]
        arr=list(s)
        for i in range(len(arr)):
            if arr[i]=='(':
                st.append(i)
            elif arr[i]==')':
                if st:
                    st.pop()
                else:
                    arr[i]='#'
        while st:
            arr[st.pop()]='#'
        ans=[]
        for ch in arr:
            if ch!='#':
                ans.append(ch)
        return "".join(ans)
        