class Solution:
    def pivotIndex(self, nums: List[int]) -> int:
        #Prefix and Postfix sum
        prefix = [0] * len(nums)
        prefixSum = 0 
        postfix = [0] * len(nums)
        postfixSum = 0
        for i, num in enumerate(nums):
            prefixSum += num
            prefix[i] = prefixSum #slotting in the currentprexfix sum

            #can actually use this same loop to calculate the postfix using - indexing in python
            postfixSum += nums[-i - 1] #arr[-5] = arr[0] for array length 5
            postfix[-i - 1] = postfixSum
        for i in range(0, len(nums)): #first index and last one are not contenders
            if i == 0:
                prevSum = 0
            else:
                prevSum = prefix[i - 1]
            if i == len(nums) - 1:
                postSum = 0
            else: 
                postSum = postfix[i + 1]
            if postSum == prevSum:
                return i
        return -1
