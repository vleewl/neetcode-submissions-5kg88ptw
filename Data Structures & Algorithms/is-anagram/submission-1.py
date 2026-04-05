class Solution:
    def isAnagram(self, s: str, t: str) -> bool:
        if len(s) != len(t):
            return False

#         #brute force method
#         # 1. Sort them
#         sorted_s = "".join(sorted(s))
#         sorted_t = "".join(sorted(t))

#         # 2. Compare them 
#         return sorted_s == sorted_t

        # Optimal solution - 2 hashmaps and compare them
        hm_s = defaultdict(int)
        hm_t = defaultdict(int)

        for i in range(len(s)):
            hm_s[s[i]] += 1
            hm_t[t[i]] += 1
        
        return hm_s == hm_t


