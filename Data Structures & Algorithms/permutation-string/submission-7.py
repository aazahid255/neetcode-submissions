# input: 2 strings
# output boolean
# edge cases: len(s2) < len(s1) return false, empty strings, always returnt rue if s1 emptry string, s1 only one char, only need to look for that one char
# all lowecase letters, spaces?  

# sliding window, hash map for frequency
# create a hash map of s1
# window size restricted by length of s1, in fact it HAS to be that size
# if character on right isnt in s1 freq map or is higher than the alotted freq, then we shift our window to not include it
# if character is in freq map and we still need to add it, we simply add it to our window and keep searching
# if the freq maps are ever the same, return True
# create freq map of s1
# create a freq map of the first s1 character of s2
# if they are equal, return true. otherwise, add the right char

class Solution:
    def checkInclusion(self, s1: str, s2: str) -> bool:
        if len(s2) < len(s1): return False
        freq1 = [0] * 26
        freq2 = [0] * 26
        for s in s1:
            freq1[ord(s) - ord('a')] += 1 # a: 1, b:1, c: 1
        for i in range(len(s1)):
            freq2[ord(s2[i]) - ord('a')] += 1
        right = len(s1)
        left = 0
        for right in range(len(s1), len(s2)):
            if freq1 == freq2: return True
            freq2[ord(s2[right]) - ord('a')] += 1
            freq2[ord(s2[left]) - ord('a')] -= 1
            left += 1
        return freq1 == freq2
        