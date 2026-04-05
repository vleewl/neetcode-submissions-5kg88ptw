class Solution:
    def twoSum(self, nums: List[int], target: int) -> List[int]:
        # # Brute force method (double for loop)
        # for idx, num in enumerate(nums):
        #     for idx2, num2 in enumerate(nums):
        #         if idx == idx2:
        #             continue
                
        #         if num + num2 == target:
        #             return [idx, idx2]
        
        # return []

        # Optimised method -> use hashmap
        hm_seen = defaultdict(int)
        # 1. Iterate through nums
        for idx, num in enumerate(nums):

            # 2. With num, get difference needed 
            # to get target
            diff = target - num

            # 3. Find difference in hashmap
            # If does not exist, add num to hashmap
            # proceed the same with next num
            idx2 = hm_seen.get(diff)

            if idx2 != None:
                return [idx2, idx]

            hm_seen[num] = idx


