class Solution:
    def longestConsecutive(self, nums: List[int]) -> int:
        if nums == []:
            return 0 
        nums.sort()
        final_count = 1
        temp_count = 1

        for i in range(len(nums) - 1):
            if (nums[i + 1] == nums[i]):
                continue 

            if (nums[i]+1 == nums[i+1]):
                temp_count += 1

            else:
                if temp_count > final_count:
                    final_count = temp_count
                temp_count = 1
        if temp_count > final_count:
                    final_count = temp_count
        return final_count

            

