class Solution:
    def isMonotonic(self, nums: List[int]) -> bool:
        inc = True
        dec = True
        i = 0
        prev = nums[0]
        while (inc or dec) and i < len(nums):

            if prev == nums[i]:
                i += 1
                continue
            elif prev > nums[i]:
                dec = False
            elif prev < nums[i]:
                inc = False
            prev = nums[i]
            i +=1

        return inc or dec
                