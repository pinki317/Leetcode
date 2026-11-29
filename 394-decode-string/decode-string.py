class Solution:
    def decodeString(self, s: str) -> str:
        stack=[]
        for ch in s:
            if ch!=']':
                stack.append(ch)
            else:
                string=[]
                while stack[-1]!='[':
                    string.append(stack.pop())
                string.reverse()
                stack.pop()
                num=[]
                while stack and stack[-1].isdigit():
                    num.append(stack.pop())
                num.reverse()
                repeat=int("".join(num))
                repeated=[]
                for _ in range(repeat):
                    repeated.extend(string)
                for c in repeated:
                    stack.append(c)
        result=[]
        while stack:
            result.append(stack.pop())
        result.reverse()

        return "".join(result)
        