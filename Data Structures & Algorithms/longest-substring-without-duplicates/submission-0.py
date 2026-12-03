class Solution:
    def lengthOfLongestSubstring(self, s: str) -> int:
        longestStr = 0
        seen = set()
        l, r = 0, 0

        while r < len(s):
            if s[r] not in seen:
                seen.add(s[r])
                r += 1
                longestStr = max(len(seen), longestStr)
            else: 
                seen.remove(s[l])
                l += 1
        return longestStr