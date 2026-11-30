class Solution:
    def isValid(self, s: str) -> bool:
        stack = []

        for i in range(len(s)):
            print(stack)
            if s[i] in "([{":
                stack.append(s[i])
            else:
                if not stack and s[i] in "})]":
                    print("not Stack")
                    return False
                else:
                    p = stack.pop()
                    print(p)
                    if not (
                        (p == "(" and s[i] == ")")
                        or (p == "{" and s[i] == "}")
                        or (p == "[" and s[i] == "]")
                    ):
                        return False

        return not stack


s = Solution()
print(s.isValid("([{}])"))
