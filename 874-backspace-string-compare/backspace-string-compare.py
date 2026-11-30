
class Solution:
    def backspaceCompare(self, s: str, t: str) -> bool:
        def build(string):
            st = []

            for ch in string:
                if ch == '#':
                    if st:
                        st.pop()
                else:
                    st.append(ch)

            return st

        return build(s) == build(t)
