class Solution:
    def isAnagram(self, s: str, t: str) -> bool:
        hash = {}

        for x in s:
            hash[x] = hash.get(x, 0) + 1
        
        for x in t:
            hash[x] = hash.get(x, 0) - 1
        
        for k, v in hash.items():
            if v != 0:
                return False

        return True