# input: integer array nums
# output: boolean true or false, if we can reach that jump
# edge cases: empty array nums, only one number in nums, negative numbers i nnums? past index same as last index? 

# dynamic programming? greedy?
# intiailzie farthest reachable to 0
# itearte through the array
# add i to our current number. this gives us our furhtst reach.
# if i is ever equal to furthest reachable, we can no longer jump and we return false
# if we make it to end of array, return true


class Solution:
    def canJump(self, nums: List[int]) -> bool:
        furthest_reach = 0
        for i in range(len(nums)):
            furthest_reach = max(furthest_reach, i + nums[i]) # 4
            if i == furthest_reach and i < len(nums) - 1: return False
        return True
        