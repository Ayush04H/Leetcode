class Solution:
    def maxSubarraySumCircular(self, nums: list[int]) -> int:
        curr_max = nums[0]
        curr_min = nums[0]
        best_max = nums[0]
        best_min = nums[0]
        total = nums[0]

        for i in nums[1:]:
            total += i
            curr_max = max(i,curr_max+i)
            curr_min = min(i,curr_min+i)
            best_max = max(best_max , curr_max)
            best_min = min(best_min,curr_min)

        if best_max < 0 :
            return best_max 
        else :
            return max(best_max , total-best_min)
        