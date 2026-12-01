class Solution:
    def checkInclusion(self, s1: str, s2: str) -> bool:
        if len(s1) > len(s2):          # FIX 2
            return False

        match = {}
        for i in range(len(s1)):
            match[s1[i]] = 1 + match.get(s1[i], 0)

        curr = {}
        for i in range(len(s1)):
            curr[s2[i]] = 1 + curr.get(s2[i], 0)

        l, r = 0, len(s1) - 1

        while r < len(s2):
            if match == curr:
                return True

            r += 1
            if r == len(s2):
                return False

            curr[s2[r]] = 1 + curr.get(s2[r], 0)   # FIX 1: i → r

            curr[s2[l]] -= 1
            if curr[s2[l]] == 0:
                del curr[s2[l]]
            l += 1

        return False