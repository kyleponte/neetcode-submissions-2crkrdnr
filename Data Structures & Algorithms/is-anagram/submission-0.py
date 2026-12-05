class Solution:
    def isAnagram(self, s: str, t: str) -> bool:
        # if not same length, return false
        # otherwise iterate through a list of the len of one, afterwards compare hashmaps with count values

        if len(s) != len(t):
            return False

        sMap = {}
        tMap = {}
        for i in range(len(s)):
            if s[i] in sMap:
                sMap[s[i]] += 1
            else:
                sMap[s[i]] = 1
            if t[i] in tMap:
                tMap[t[i]] += 1
            else:
                tMap[t[i]] = 1
        
        if sMap == tMap:
            return True
        else:
            return False