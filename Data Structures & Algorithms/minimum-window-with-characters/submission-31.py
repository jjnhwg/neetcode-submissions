class Solution:
    def minWindow(self, s: str, t: str) -> str:


        count1 = {}
        
        for i in range(len(t)):
            count1[t[i]] = 1 + count1.get(t[i], 0)   

        need = len(count1)
        have = 0

        l, r = 0, 0
        count2 = {}
        best_len = float("inf")
        best_l = 0

        while r < len(s):
            # 1. add the new letter first
            count2[s[r]] = 1 + count2.get(s[r], 0)
            if s[r] in count1 and count2[s[r]] == count1[s[r]]:
                have += 1

            # 2. while the window is valid, save it and shrink from the left
            while have == need:
                if r - l + 1 < best_len:
                    best_len = r - l + 1 
                    best_l = l 
                count2[s[l]] -= 1
                if s[l] in count1 and count2[s[l]] < count1[s[l]]:
                    have -= 1
                l += 1

            # 3. move right
            r += 1
        
        if best_len == float("inf"):
            return ""
        else:
            return s[best_l: best_l + best_len]

    