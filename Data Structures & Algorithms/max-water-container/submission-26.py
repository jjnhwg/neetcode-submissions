class Solution:
    def maxArea(self, heights: List[int]) -> int:

        '''
        input array of bars that represent the height, the output being the max area between 
        two bars
        '''

        l, r = 0, len(heights) - 1 

        res = 0

        while l < r: 
            newMax = (r - l) * min(heights[r], heights[l])
            res = max(res, newMax) 

            if heights[l] < heights[r]:
                l += 1 
            else:
                r -= 1 
        

        return res




        