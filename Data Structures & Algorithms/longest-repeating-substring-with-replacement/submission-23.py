class Solution:
    def characterReplacement(self, s: str, k: int) -> int:
        '''
        input given is a string of all caps and k representing how many chars we can switch 
        output is the amount of the longest substring 

        we can find if a window is a vlid if totalwindow - the max chars in that window is <= k 
        '''

        l, r = 0, 0 
        res = 0 
        count = {}
        maxf = 0

        while r < len(s):
            count[s[r]] = 1 + count.get(s[r], 0)
            maxf = max(maxf, count[s[r]])
            window = r - l + 1

            while r - l + 1 - maxf > k:
                count[s[l]] -= 1
                l += 1

            res = max(res, r - l + 1)

            r += 1 
        
        return res
            
            

            




