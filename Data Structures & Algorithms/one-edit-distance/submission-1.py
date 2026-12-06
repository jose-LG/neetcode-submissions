class Solution:
    def isOneEditDistance(self, s: str, t: str) -> bool:
        if s == t or abs(len(s) - len(t)) > 1:
            return False #0 edit distance away or too long/too short to one edit

        if len(s) > len(t):
            #then we must delete one
            sCounter = 0
            haveDeleted = False
            for tCounter in range(len(t)):
                if t[tCounter] != s[sCounter]: #if the chars are not equal
                    if haveDeleted:
                        return False
                    else:
                        haveDeleted = True
                        sCounter += 1
                        if t[tCounter] != s[sCounter]:
                            return False
                sCounter += 1
            return True
                

        if len(s) < len(t):
            #then we must insert one
            tCounter = 0
            haveInserted = False
            for sCounter in range(len(s)):
                if s[sCounter] != t[tCounter]: #if the chars are not equal
                    if haveInserted:
                        return False
                    else:
                        haveInserted = True
                        tCounter += 1
                        if s[sCounter] != t[tCounter]:
                            return False
                tCounter += 1
            return True
        
        if len(s) == len(t): #but they are not equal:
            #replacement must work
            tCounter = 0
            haveChanged = False
            for sCounter in range(len(s)):
                if s[sCounter] != t[tCounter]: #if the chars are not equal
                    if haveChanged:
                        return False
                    else:
                        haveChanged = True
                tCounter += 1
            return True
