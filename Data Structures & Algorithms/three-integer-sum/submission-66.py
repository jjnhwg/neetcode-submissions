class Solution:
    def threeSum(self, nums: List[int]) -> List[List[int]]:
        '''
        input is the an array of nums with the output being an array of arrays where we can add the values that equal to zero 
        '''
        
        nums.sort()
        res = []

        for i in range(len(nums)):

            l = i + 1
            r = len(nums) - 1 
            if i > 0 and nums[i - 1] == nums[i]:
                continue 
                 
            while l < r: 
                target = nums[l] + nums[i] + nums[r]

                if target == 0:

                    res.append([nums[l], nums[r], nums[i]])
                    l += 1 

                    while l < r and nums[l] == nums[l - 1]:
                        l += 1


                elif target < 0: 
                    l += 1
                else: 
                    r -= 1 
        
        return res 
                
