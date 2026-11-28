class Solution:
    def sortPeople(self, names: List[str], heights: List[int]) -> List[str]:
        orderedHeights = []
        namesOrdered = []
        for name, height in zip(names, heights):
            orderedHeights.append((-height, name))
        heapq.heapify(orderedHeights)
        while orderedHeights:
            name = heapq.heappop(orderedHeights)[1]
            namesOrdered.append(name)
        return namesOrdered