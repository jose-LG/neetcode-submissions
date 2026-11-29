class Solution:
    def backspaceCompare(self, s: str, t: str) -> bool:
        remainingStack = []

        for char in s:
            if char == '#':
                #then we should not add this and pop if we can from remainingStack
                if remainingStack:
                    remainingStack.pop()
            else:
                remainingStack.append(char)
        remainingStackT = []

        for char in t:
            if char == '#':
                #then we should not add this and pop if we can from remainingStack
                if remainingStackT:
                    remainingStackT.pop()
            else:
                remainingStackT.append(char)
        return "".join(remainingStackT) == "".join(remainingStack)
