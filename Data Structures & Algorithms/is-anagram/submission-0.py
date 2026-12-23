class Solution:
    def isAnagram(self, s: str, t: str) -> bool:
        if len(s) != len(t):
            return False
        
        hashmap = {}

        for x in s:
            hashmap[x] = 1 + hashmap.get(x, 0)

        for x in t:
            if x in hashmap:
                hashmap[x] = hashmap.get(x, 0) - 1
            else:
                return False
            if hashmap.get(x, 0) < 0:
                return False

        return True