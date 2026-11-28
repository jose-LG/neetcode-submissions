import math
class Solution:
    def pickGifts(self, gifts: List[int], k: int) -> int:
        gifts = [-x for x in gifts]
        heapq.heapify(gifts)

        while gifts and k > 0:
            highestPileAmount = -heapq.heappop(gifts)
            newPileAmt  = -math.floor(math.sqrt(highestPileAmount))

            #Push back onto heap
            heapq.heappush(gifts, newPileAmt)
            k -= 1
        gifts = [-x for x in gifts]
        return sum(gifts)