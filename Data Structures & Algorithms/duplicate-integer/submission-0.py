class Solution:
    def hasDuplicate(self, nums: List[int]) -> bool:
        if len(nums) <= 1:
            return False
        
        hm_nums = defaultdict(int)

        #brute force method
        for num in nums:
            hm_nums[num] += 1

            if hm_nums[num] > 1:
                return True
        
        return False
            

        