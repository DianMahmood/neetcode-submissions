class Solution:
    def lengthOfLongestSubstring(self, s: str) -> int:
        charsSet = set()
        maxLen = 0
        l = 0

        for r in range(0, len(s)):
            # shrink substring if duplicate
            while s[r] in charsSet:
                charsSet.remove(s[l])
                l += 1
            # expand substring if no duplicate
            charsSet.add(s[r])
            maxLen = max(maxLen, (r - l + 1))
            r += 1
        
        return maxLen