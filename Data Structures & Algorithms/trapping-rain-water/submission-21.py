class Solution:
    def trap(self, height: List[int]) -> int:
        '''
        instinct is to move inwards based on if the left wall or the right wall is less than because when you move inward
        the smaller bar you know that the smaller wall is the cap 

        
        '''

        l, r = 0, len(height) - 1
        leftMax, rightMax = height[l], height[r]

        res = 0 

        while l < r:
            if leftMax < rightMax:
                l += 1 
                leftMax = max(height[l],leftMax)
                res += leftMax - height[l] 
            
            else:
                r -= 1 
                rightMax = max(height[r], rightMax)
                res += rightMax - height[r]
        
        return res






        