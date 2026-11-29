class Solution:
    def calculateTime(self, keyboard: str, word: str) -> int:
        locationMap = defaultdict(int)
        numOfMoves = 0
        prevIndex = -1
        for i, char in enumerate(keyboard):
            locationMap[char] = i 
        for i, char in enumerate(word):
            if i == 0:
                #then we add the current location of the index
                numOfMoves = locationMap[char]
                prevIndex = locationMap[char]
            else:
                numOfMoves += abs(prevIndex - locationMap[char])
                prevIndex = locationMap[char]
        return numOfMoves