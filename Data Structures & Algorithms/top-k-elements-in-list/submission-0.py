class Solution:
    def topKFrequent(self, nums: List[int], k: int) -> List[int]:
        if len(nums) == 0 or k > len(nums):
            return False

        #brute force method
        hm_freq = defaultdict(int)

        for num in nums:
            hm_freq[num] += 1

        return sorted(hm_freq, key=hm_freq.get, reverse = True)[:k]





        