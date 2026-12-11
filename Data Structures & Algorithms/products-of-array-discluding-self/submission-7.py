class Solution:
    def productExceptSelf(self, nums: List[int]) -> List[int]:
        #algorithm/trick is to use a prefix and a postfix:
        
        #prefix
        prefix = [0] * len(nums)
        runningProduct = 1

        for i, num in enumerate(nums):
            runningProduct *= num

            prefix[i] = runningProduct

        postfix = [0] * len(nums)
        runningProduct = 1

        for i in range(len(nums) - 1, -1, -1):
            runningProduct *= nums[i]

            postfix[i] = runningProduct
        
        #now we know the rule that for any given num, the 
        ans = [0] * len(nums)

        for i in range(len(nums)):
            if i == 0:
                ans[0] = postfix[1]
                continue
            if i == len(nums) - 1:
                ans[-1] = prefix[-2]
                continue
            ans[i] = prefix[i - 1] * postfix[i + 1]
        return ans