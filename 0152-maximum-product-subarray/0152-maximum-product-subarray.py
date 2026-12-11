class Solution:
    def maxProduct(self, nums: list[int]) -> int:
        curr_max = curr_min = global_max = nums[0]
        for i in nums[1:]:
            if i < 0:
              curr_max,curr_min = curr_min,curr_max
            curr_max = max(i , curr_max * i)
            curr_min = min(i , curr_min * i)
            global_max = max(curr_max,global_max)
        return global_max

        