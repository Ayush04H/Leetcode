class Solution:
    def getMaxLen(self, nums: list[int]) -> int:
        pos = neg = best = 0
        for i in nums:
            if i == 0:
                pos = neg = 0 
            elif i > 0:
                pos += 1
                neg = neg + 1 if neg > 0 else 0 
            else:
                new_pos = neg + 1 if neg > 0 else 0 
                new_neg = pos + 1
                pos , neg = new_pos , new_neg

            best = max(pos,best)

        return best
        