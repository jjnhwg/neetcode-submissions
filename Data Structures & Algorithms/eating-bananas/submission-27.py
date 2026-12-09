class Solution:
    def minEatingSpeed(self, piles: List[int], h: int) -> int:

        r = max(piles)
        l = 1

        while l <= r:
            #check each number in the pile and add the hours to see if its valid if not valid 
            mid = (l + r) // 2
            hours = 0
            
            for num in piles:
                hours += math.ceil(num / mid)
            if hours > h:
                #speed that doesnt work so you have to eat faster 
                l = mid + 1 
            
            else:
                res = mid
                r = mid - 1
            

        return res


     