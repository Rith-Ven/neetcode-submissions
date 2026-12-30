class Solution:
    def checkInclusion(self, s1: str, s2: str) -> bool:
        # hashmap solution (not most optimal, come back to
        # sliding window solution later)
        if len(s1) > len(s2): return False
        s1Count = {}

        for c in s1:
            s1Count[c] = 1 + s1Count.get(c, 0)
        
        matchesNeeded = len(s1Count)

        for i in range(len(s2)):
            currMatches = 0
            s2Count = {}

            for j in range(i, len(s2)):
                s2Count[s2[j]] = 1 + s2Count.get(s2[j],0)
                if s1Count.get(s2[j], 0) < s2Count[s2[j]]:
                    break
                if s1Count.get(s2[j], 0) == s2Count[s2[j]]:
                    currMatches += 1
                if currMatches == matchesNeeded:
                    return True
        return False

            

