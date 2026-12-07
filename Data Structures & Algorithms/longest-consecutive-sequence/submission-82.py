class Solution:
    def longestConsecutive(self, nums: List[int]) -> int:


        seen = set(nums)

        res = 0 

        for i in range(len(nums)):
            if nums[i] - 1 in seen:
                continue 
            temp = 0 
            val = nums[i]
            while val in seen:
                val += 1
                temp += 1
            
            res = max(res, temp)
    
        return res
            
        

        