class Solution:
    def minimumRecolors(self, blocks: str, k: int) -> int:
        #this question is really asking, what is the min number of white blocks in any given k sized window for an input of blocks?
        l = 0
        r = k - 1 #because the length of k - 1 -> 0 is k
        #two for loops, one for the initial window pass and the second for the window slide across the array
        minNumOfOperations = float('-inf')
        currNumOfOperations = 0
        for i in range(l, k):
            if blocks[i] == 'W':
                currNumOfOperations += 1
        
        minNumOfOperations = currNumOfOperations
    
        
        while r + 1 <= len(blocks) - 1:
            #remove current l and add next right
            if blocks[l] == 'W':
                currNumOfOperations -= 1
            l += 1
            if blocks[r + 1] == 'W':
                currNumOfOperations += 1
            r += 1
            minNumOfOperations = min(currNumOfOperations, minNumOfOperations)
        return minNumOfOperations
