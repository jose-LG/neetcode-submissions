class Solution:
    def arraySign(self, nums: List[int]) -> int:
        isPositive = True
        for num in nums:
            if num == 0:
                #early end
                return 0
            elif not isPositive and num < 0:
                isPositive = True
            elif isPositive and num < 0:
                isPositive = False
        if isPositive:
            return 1
        else:
            return -1
