# input: integer array nums
# output: integer of lcs
# edge cases: nums is empty, return 0, if there is a tie, we just return the same number
# all separated, just return 1, one long consecutive sequence return the length
# brute force is sort and then count consecutive occurrences

# hash set
# put all nums in a hash set
# initlaize max_len to -1
# iterate through the set
# if nums - 1 is in the set, we continue, this cant be the start of a consecutive seuqence
# if nums -1 ISNT in the set, we have found the start. keep iterating until nums is longer in the set, and then record max length
# return the max langth after we hvae iteratedd


class Solution:
    def longestConsecutive(self, nums: List[int]) -> int:
        hashSet = set(nums)
        maxLen = 0
        for num in hashSet:
            if num - 1 in hashSet:
                continue
            length = 0
            while num in hashSet:
                length += 1
                num = num + 1
            maxLen = max(maxLen, length)
        return maxLen
        