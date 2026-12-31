# input: integer array nums
# output: list of list of integers, all triplets that add up to 0
# edge cases: empty nums, return an empty list. if there are duplicates, only return one of the triplets. if there is only one triplet, just return that one in a list. order of return? negative numbers? can same number used more than once?

# 2 pointer algo
# nums[i] + nums[j] = -nums[k]
# we need to iterate through nums. set the current integer to a target by taking its negative, and then running 2 sum on the rest of the array. if we ever reach the target, add all 3 to the output array
# when pciking an intial num, skip if it is a duplicate
# same with our 2 sum algo

# -1, 0, 0, 1
class Solution:
    def threeSum(self, nums: List[int]) -> List[List[int]]:
        output = []
        nums.sort()
        for i in range(len(nums)):
            if i > 0 and nums[i] == nums[i - 1]:
                continue
            target = -nums[i]
            j = i + 1 # 0
            k = len(nums) - 1 # 1
            while(j < k): # j = 3, k = 3
                if nums[j] + nums[k] == target: # target = 1
                    output.append([nums[j], nums[k], -target])
                    j = j + 1
                    while j < k and nums[j] == nums[j - 1]:
                        j = j + 1
                elif nums[j] + nums[k] < target:
                    j = j + 1
                elif nums[j] + nums[k] > target:
                    k = k - 1
        return output 
        