class Solution:
    def lengthOfLongestSubstring(self, s: str) -> int:

        '''
        we can use a sliding window to add or remove chars based on if its in the window or not
        when its in the window you remove left and then you move the window forward
        our window size will be based upon the largest window size

        we use a hashmap to track to see whats already in the window at each window size 

        '''

        l, r = 0, 0 

        seen = set()
        res = 0 

        while r < len(s):
            while s[r] in seen:
                seen.remove(s[l])
                l += 1 
            res = max(res, r - l + 1)


            seen.add(s[r])

            r += 1
        
        return res
            



        