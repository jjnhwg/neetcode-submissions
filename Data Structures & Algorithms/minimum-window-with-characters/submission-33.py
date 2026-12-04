class Solution:
    def minWindow(self, s: str, t: str) -> str:

        '''
        input is two strings find the shortest substring of s that contains all letters of t 
        '''

        count1 = {}

        for i in range(len(t)):
            count1[t[i]] = 1 + count1.get(t[i], 0)

        l, r = 0, 0
        count2 = {}
        have = 0
        need = len(count1)

        length = float("inf")
        start = 0 


        while r < len(s):
            count2[s[r]] = 1 + count2.get(s[r], 0)
            if s[r] in count1 and count2[s[r]] == count1[s[r]]:
                have += 1

            while have == need:
                if length < r - l + 1:
                    length = length
                else:
                    length = r - l + 1 
                    start = l


                count2[s[l]] -= 1

                if s[l] in count1 and count1[s[l]] > count2[s[l]]:
                    have -=1 
                
                l += 1
            
            r += 1
        

        if length == float("inf"):
            return ""
        else:
            return s[start: start + length]

            








