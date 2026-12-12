class Solution:
    def maximumSum(self, arr: list[int]) -> int:
        no_del=best = arr[0]
        one_del = float('-inf')
        for x in arr[1:]:
            one_del = max(no_del , one_del+x)
            no_del = max(x,no_del+x)
            best = max(best,one_del,no_del)

        return best