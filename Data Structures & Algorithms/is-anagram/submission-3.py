class Solution:
    def isAnagram(self, s: str, t: str) -> bool:
        countS = defaultdict(int)
        countT = defaultdict(int)

        for letter in s:
            countS[letter] += 1
        
        for letter in t:
            countT[letter] += 1

        if countS == countT:
            return True
        return False
        