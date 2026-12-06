class Solution:
    def findLonelyPixel(self, picture: List[List[str]]) -> int:
        row_counts = defaultdict(int)
        col_counts = defaultdict(int)
        resCount = 0

        for i, row in enumerate(picture):
            for j, pixel in enumerate(row):
                if pixel == 'B': #then we need to mark this row and col of having a B
                    row_counts[i] += 1
                    col_counts[j] += 1
        for i, row in enumerate(picture):
            for j, pixel in enumerate(row):
                if pixel == 'B':
                    if row_counts[i] == 1 and col_counts[j] == 1:
                        resCount += 1
        return resCount