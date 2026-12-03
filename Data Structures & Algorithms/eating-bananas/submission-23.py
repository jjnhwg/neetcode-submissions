class Solution:
    def minEatingSpeed(self, piles: List[int], h: int) -> int:
        '''
        input given is the amount of piles of bananas koko wants to eat 

        also we have the amount of hours we want to allocate to eat these bananas 

        what we need to return is the lowest k bananas per rate to eat the bananas within the amount of hours that we have 


        1231232 18 99999
        '''

        l, r = 1, max(piles)
        res = r

        while l <= r:
            mid = (l + r) // 2
            hours = 0

            for ban in piles:
                hours += math.ceil(float(ban) / mid)
            
            if hours > h:
                l = mid + 1
            else:
                res = mid
                r = mid - 1 
            
        return res 

        
                




            


