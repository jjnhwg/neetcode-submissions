class Solution:
    def lengthOfLongestSubstring(self, s: str) -> int:

        '''
        we can use a sliding window to add or remove chars based on if its in the window or not
        when its in the window you remove left and then you move the window forward
        our window size will be based upon the largest window size

        we use a hashmap to track to see whats already in the window at each window size 

        '''

        l, r = 0, 0 

        seen = {}
        res = 0 

        while r < len(s):
            if s[r] in seen and seen[s[r]] >= l:
                index = seen[s[r]]
                l = index + 1 
            
            res = max(res, r - l + 1)

            seen[s[r]] = r
            r += 1
        
        return res
            



        