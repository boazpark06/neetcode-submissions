class Solution:
    def characterReplacement(self, s: str, k: int) -> int:
        myHash = {}
        l = 0
        result = 0
        maxF = 0

        for r in range(len(s)):
            myHash[s[r]] = myHash.get(s[r], 0) + 1
            maxF = max(maxF, myHash[s[r]])

            while (r - l + 1) - maxF > k:
                myHash[s[l]] -= 1
                l += 1

            result = max(result, (r - l + 1))
        return result
    
# Time = O(n), Space = O(1)
        