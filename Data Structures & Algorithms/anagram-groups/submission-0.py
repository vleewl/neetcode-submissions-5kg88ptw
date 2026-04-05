class Solution:
    def groupAnagrams(self, strs: List[str]) -> List[List[str]]:
        if len(strs) <= 1:
            return [strs]

        # Assumptions:
        # 1. Input will all be lowercased
        # 2. Output will follow casing of input (all lower)

        
        #Brute Force method
        # 1. Iterate through the list
        # 2. Sort each word and put them into hashmap accordingly

        hm_grouping = {}

        for word in strs:
            sorted_word = "".join(sorted(word))
            
            if sorted_word in hm_grouping: 
                hm_grouping[sorted_word].append(word)
            else:
                hm_grouping[sorted_word] = [word]

        grouped_anagrams = list(hm_grouping.values())

        return grouped_anagrams
            


