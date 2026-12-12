class Solution:
    def isValid(self, s: str) -> bool:
        stack = []
        for val in s:
            print(val, stack)
            if val in ['(','{','[']:
                stack.append(val)
            else:
                if not stack:
                    return False
                if val == ']' and stack[-1] != '[':
                    return False
                if val == ')' and stack[-1] != '(':
                    return False
                if val == '}' and stack[-1] != '{':
                    return False
                stack.pop()
        if stack:
            return False
        return True