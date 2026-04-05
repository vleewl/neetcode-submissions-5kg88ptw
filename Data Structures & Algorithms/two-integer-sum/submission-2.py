class Solution:
    def twoSum(self, nums: List[int], target: int) -> List[int]:
        # # Brute force method (double for loop)
        # for i in range(len(nums)):
        #     for j in range(i + 1, len(nums)):
        #         if nums[i] + nums[j] == target:
        #             return [i, j]
        # return []

        # Optimised method -> use hashmap
        num_to_idx = {}
        # 1. Iterate through nums
        for i, num in enumerate(nums):

            # 2. With num, get difference needed 
            # to get target
            diff = target - num

            # 3. Find difference in hashmap
            # If does not exist, add num to hashmap
            # proceed the same with next num
            if diff in num_to_idx:
                return [num_to_idx[diff], i]

            num_to_idx[num] = i
        
        return []


