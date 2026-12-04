class Solution:
    def findMin(self, nums: List[int]) -> int:


        l, r = 0, len(nums) - 1 

        while l < r: 
            mid = (l + r) // 2


            if nums[mid] > nums[r]: #what if mid is the smallest already though 
                l = mid + 1 
            elif nums[mid] < nums[r]:
                r = mid  
        
        return nums[l]

            #if mid > rightost:
            #cut off happens on the right side 

            #if mid < rightmost:
            #we can move to the left because there is a smaller mid probaly 


  

        

        