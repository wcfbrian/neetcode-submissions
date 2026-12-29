class Solution:
    def isAnagram(self, s: str, t: str) -> bool:

        # case 1: s length must be same as t length
        if len(s) != len(t):
            return False

        # case 2: all part of s must align with part of t
        countS, countT = {}, {}

        for i in range(len(s)):
            countS[s[i]] = 1 +  countS.get(s[i],0)
            countT[t[i]] = 1 +  countT.get(t[i],0)

        for c in countS:
            if countS[c] != countT.get(c,0):
                return False

        return True 