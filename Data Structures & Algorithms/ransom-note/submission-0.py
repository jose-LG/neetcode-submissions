class Solution:
    def canConstruct(self, ransomNote: str, magazine: str) -> bool:
        #this question is asking if the counts of magazine contain at least all counts of ransomNote
        magazineCount = Counter(list(magazine)) #now we have a hashmap of ransomNoteCount
        for char in ransomNote:
            if char in magazineCount:
                if magazineCount[char] <= 0:
                    return False
                else:
                    magazineCount[char] -= 1
            else:
                return False
        return True
