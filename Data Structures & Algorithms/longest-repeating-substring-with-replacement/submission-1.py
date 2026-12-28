class Solution:
    def characterReplacement(self, s: str, k: int) -> int:
        
        # want to find the most freq char 
        hashmap = {}
        res = 0 # len of longest substring w one distinct char
        l = 0
        maxFreq = 0

        for r in range(len(s)):
            hashmap[s[r]] = 1 + hashmap.get(s[r],0)
            maxFreq = max(maxFreq, hashmap[s[r]])
            # adjust the window of the substring if
            # number of replacements is NOT at most k

            # calculate number of replacements by doing:
            # len of the current substring - most freq char
            while (r - l + 1) - maxFreq> k:
                hashmap[s[l]] -= 1
                l += 1

            # update len longest substring w one distinct char
            res = max(res, r-l+1)
        return res



