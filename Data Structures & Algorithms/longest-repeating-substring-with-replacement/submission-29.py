class Solution:
    def characterReplacement(self, s: str, k: int) -> int:
        '''
        input is a string and an integer representing how many chars we can represent 

        output is the longest window 
        '''

        l, r = 0, 0 
        count = {}

        maxCount = 0 
        res = 0 

        while r < len(s):
            count[s[r]] = 1 + count.get(s[r], 0)
            maxCount = max(maxCount, count[s[r]])
            
            while (r - l + 1) - maxCount > k:
                count[s[l]] -= 1
                l += 1
            res = max(res, r - l + 1)

            
            r += 1 


        return res

        