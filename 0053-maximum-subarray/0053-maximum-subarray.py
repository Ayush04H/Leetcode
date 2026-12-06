class Solution:
    def maxSubArray(self, nums: list[int]) -> int:
        global_max = nums[0]
        curr_max = nums[0]
        for i in range(1,len(nums)):
            if(curr_max + nums[i] < nums[i]):
                curr_max = nums[i]
            else:
                curr_max += nums[i]

            global_max = max(curr_max,global_max)
        return global_max 

        