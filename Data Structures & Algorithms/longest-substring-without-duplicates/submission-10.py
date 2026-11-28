class Solution:
    def lengthOfLongestSubstring(self, s: str) -> int:
        windowChars = set()
        maxLen = 0
        l = 0

        for r in range(len(s)):
            while s[r] in windowChars:
                windowChars.remove(s[l])
                l += 1

            maxLen = max(maxLen, (r - l + 1))
            windowChars.add(s[r])
            r += 1
        
        return maxLen