class Solution:
    def isValid(self, s: str) -> bool:
        dic = {
            '[' : ']',
            '(' : ')',
            '{' : '}'
        }

        stack = []

        for e in s:
            print(stack)
            if not stack:
                stack.append(e)
            elif stack[-1] in dic and dic[stack[-1]] == e:
                stack.pop()
            else:
                stack.append(e)
        return not stack

        