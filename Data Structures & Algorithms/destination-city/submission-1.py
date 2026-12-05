class Solution:
    def destCity(self, paths: List[List[str]]) -> str:
        startDestinations = set()
        endDestinations = set()
        for pair in paths:
            startCity = pair[0]
            endCity = pair[1]
            startDestinations.add(startCity)
            endDestinations.add(endCity)
        for pair in paths:
            endCity = pair[1]
            if endCity not in startDestinations: #then we don't ever start from here and we always end here
                return endCity
                