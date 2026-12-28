class Solution:
    def characterReplacement(self, s: str, k: int) -> int:
        hashmap = {}
        res = 0
        l = 0
        maxFreq = 0
        # want to replace w the most freq char 
        for r in range(len(s)):

            # counting most frequent letter
            hashmap[s[r]] = 1 + hashmap.get(s[r], 0)
            maxFreq = max(maxFreq, hashmap[s[r]])

            # num of replacements can't be bigger than k 
            # numRep = length of curr substring - freq char
            while (r - l + 1) - maxFreq > k:
                hashmap[s[l]] -= 1
                l += 1
            res = max(res, r - l + 1)

        return res





