class Solution:
    def twoSum(self, nums: List[int], target: int) -> List[int]:
        # Brute force method (double for loop)

        for idx, num in enumerate(nums):
            for idx2, num2 in enumerate(nums):
                if idx == idx2:
                    continue
                
                if num + num2 == target:
                    return [idx, idx2]
        
        return []

