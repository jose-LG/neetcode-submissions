class Solution:
    def maxNumberOfBalloons(self, text: str) -> int:
        #count the nums of chars needed in balloons
        #1, b

        numInstance = 0
        countMap = defaultdict(int)
        for char in text:
            countMap[char] += 1

        while True:
            b = 'b'
            a = 'a'
            l = 'l'
            o = 'o'
            n = 'n'
            s = 'n'
            if countMap[b] >= 1 and countMap[a] >= 1 and countMap[l] >= 2 and countMap[o] >= 2 and countMap[n] >= 1 :
                countMap[b] -= 1
                countMap[a] -= 1
                countMap[l] -= 2
                countMap[o] -= 2
                countMap[n] -= 1
                numInstance += 1
            else:
                break
        return numInstance