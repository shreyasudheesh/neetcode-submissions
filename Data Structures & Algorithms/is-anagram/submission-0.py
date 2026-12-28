class Solution:
    def isAnagram(self, s: str, t: str) -> bool:
        if len(s) != len(t):
            return False
        hashset = {}

        for i in range(len(s)):
            hashset[s[i]]=hashset.get(s[i],0)+1
            hashset[t[i]]=hashset.get(t[i],0)-1
        return all(v==0 for v in hashset.values())
        