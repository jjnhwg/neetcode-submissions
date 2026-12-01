class Solution:
    def trap(self, height: List[int]) -> int:
        '''
        input an array of height bars where water is trapped between the two bars as well which is the output

        to determine if there is water in between the bars we can check the height of the bar and then use the highest
        from the left and highest from the right to find the water level of it 
        '''

        l, r = 0, len(height) - 1 

        leftMax = height[l]
        rightMax = height[r]
        res = 0

        while l < r:
            if leftMax < rightMax:
                l += 1 
                leftMax = max(leftMax, height[l])
                res += leftMax - height[l]
            
            else:
                r -= 1 
                rightMax = max(rightMax, height[r])
                res += rightMax - height[r]
        return res
        

            

        