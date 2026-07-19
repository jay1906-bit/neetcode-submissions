class Solution:
    def isAnagram(self, s: str, t: str) -> bool:
        hash_s = defaultdict(int)
        for l in s:
            hash_s[l] +=1
        hash_t = defaultdict(int)
        for l in t:
            hash_t[l] +=1
        return hash_s == hash_t