class Solution:
    def calculateTime(self, keyboard: str, word: str) -> int:
        locationMap = defaultdict(int)
        numOfMoves = 0
        prevIndex = 0
        for i, char in enumerate(keyboard):
            locationMap[char] = i 
        for i, char in enumerate(word):
            numOfMoves += abs(prevIndex - locationMap[char])
            prevIndex = locationMap[char]
        return numOfMoves