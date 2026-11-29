class Solution:
    def isStrobogrammatic(self, num: str) -> bool:
        l = 0
        r = len(num) - 1
        forbiddenNums = {'2', '3', '4', '5', '7'}
        while l <= r:
            
            if num[l] == '6' and num[r] != '9':
                return False
            elif num[l] == '9' and num[r] != '6':
                return False
            elif num[l] == '8' and num[r] != '8':
                return False
            elif num[l] == '1' and num[r] != '1':
                return False
            elif num[l] == '0' and num[r] != '0':
                return False
            elif num[l] in forbiddenNums or num[r] in forbiddenNums:
                return False
            l += 1
            r -= 1
        return True