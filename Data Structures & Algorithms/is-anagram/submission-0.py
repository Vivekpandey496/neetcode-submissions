class Solution:
    def isAnagram(self, s: str, t: str) -> bool:
        sset = {}
        tset = {}
        for i in s:
            sset[i] = sset.get(i,0)+1
        for i in t:
            tset[i] = tset.get(i,0)+1
        if sset == tset:
            return True
        else:
            return False