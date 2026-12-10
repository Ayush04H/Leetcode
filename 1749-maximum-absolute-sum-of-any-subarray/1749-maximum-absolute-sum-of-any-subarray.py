class Solution:
    def maxAbsoluteSum(self, nums: list[int]) -> int:
        curr_min = curr_max = best_max = best_min = nums[0]
        for i in nums[1:]:
            curr_max = max(i , curr_max + i)
            best_max = max(best_max , curr_max)
            curr_min = min(i , curr_min + i)
            best_min = min(best_min , curr_min)

        return max(abs(best_max),abs(best_min))
        