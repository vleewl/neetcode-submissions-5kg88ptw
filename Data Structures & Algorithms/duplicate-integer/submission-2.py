class Solution:
    def hasDuplicate(self, nums: List[int]) -> bool:
        # Better solution would be to use set()
        # set() ensures no duplicated values 
        # set() requires no importing
        # defaultdict() requires importing

        set_nums = set(nums)

        if len(nums) != len(set_nums):
            return True
        
        return False

        # hm_nums = defaultdict(int)

        # for num in nums:
        #     hm_nums[num] += 1

        #     if hm_nums[num] > 1:
        #         return True
        
        # return False
            

        