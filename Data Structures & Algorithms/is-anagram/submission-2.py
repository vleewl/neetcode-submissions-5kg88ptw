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

        # # Optimal solution - 2 hashmaps and compare them
        # hm_s = defaultdict(int)
        # hm_t = defaultdict(int)

        # for i in range(len(s)):
        #     hm_s[s[i]] += 1
        #     hm_t[t[i]] += 1
        
        # return hm_s == hm_t

        # Best solution - 1 hashmap
        # string s will add to count
        # string t will minus from count
        # should cancel out and equal to 0 

        hm_str = defaultdict(int)

        for char1, char2 in zip(s, t):
            hm_str[char1] += 1
            hm_str[char2] -= 1
        
        return all(v == 0 for v in hm_str.values())


