class Solution:
    def minWindow(self, s: str, t: str) -> str:





        def is_valid(count1, count2):
            for c in count1:
                if count2.get(c, 0) < count1[c]:
                    return False
            return True

        count1 = {}
        
        for i in range(len(t)):
            count1[t[i]] = 1 + count1.get(t[i], 0)   

        l, r = 0, 0
        count2 = {}
        best_len = float("inf")
        best_l = 0

        while r < len(s):
            # 1. add the new letter first
            count2[s[r]] = 1 + count2.get(s[r], 0)

            # 2. while the window is valid, save it and shrink from the left
            while is_valid(count1, count2):

                if r - l + 1 < best_len:
                    best_len = r - l + 1 
                    best_l = l 
                
                count2[s[l]] -= 1
                if count2[s[l]] == 0:
                    del count2[s[l]]
                l += 1

            # 3. move right
            r += 1
        
        if best_len == float("inf"):
            return ""
        else:
            return s[best_l: best_l + best_len]

    