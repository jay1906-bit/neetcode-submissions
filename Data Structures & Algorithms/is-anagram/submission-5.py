class Solution:
    def isAnagram(self, s: str, t: str) -> bool:
        hash_s = defaultdict()
        for l in s:
            hash_s[l] = hash_s.get(l,0)+1
        hash_t = defaultdict()
        for l in t:
            hash_t[l] = hash_t.get(l,0)+1
        return hash_s == hash_t