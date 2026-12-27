class Solution:
    def lengthOfLongestSubstring(self, s: str) -> int:
        l = 0
        dupes = set() # z, x, y
        max_len = 0
        for r in range(len(s)): # l = 1, r = 3
            while s[r] in dupes:
                dupes.remove(s[l])
                l += 1
            dupes.add(s[r])
            max_len = max(max_len, r - l + 1) # 3
        return max_len