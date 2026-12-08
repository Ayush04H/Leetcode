class Solution:
    def majorityElement(self, arr: list[int]) -> int:
        c = 1 
        cand = arr[0]

        for i in range(1,len(arr)):
            if arr[i] == cand:
                c+=1
            elif c== 0:
                cand = arr[i]
                c = 1
            else:
                c -= 1

        return cand
        