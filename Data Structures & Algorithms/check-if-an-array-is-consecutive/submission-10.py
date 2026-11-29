class Solution:
    def isConsecutive(self, nums: List[int]) -> bool:
        i = 0
        numsSet = set(nums)
        minNum = float('inf')
        maxNum = float('-inf')

        for currNum in nums:
            minNum = min(minNum, currNum)
            maxNum = max(maxNum, currNum)
        if len(numsSet) != abs(maxNum - minNum) + 1 or len(numsSet) != len(nums):
            #then 
            return False

        return True