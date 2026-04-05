class Solution:
    def topKFrequent(self, nums: List[int], k: int) -> List[int]:
        if len(nums) == 0:
            return []

        #brute force method
        hm_freq = defaultdict(int)

        for num in nums:
            hm_freq[num] += 1

        bucket_sort = _bucket_sort(nums, k)
        print(f'bucket_sort: {bucket_sort}')
        return sorted(hm_freq, key=hm_freq.get, reverse = True)[:k]

def _bucket_sort(arr, k):
    # 1. Create n buckets
    count = Counter(arr) # returns with freq of every key
    buckets = [[] for _ in range(len(arr) + 1)]

    # 2. Put array elements into different buckets
    for num, freq in count.items():
        buckets[freq].append(num)  
        
    result = []
    # Go through buckets in reverse -> highest freq to lowest
    for i in range(len(buckets) - 1, 0, -1):
        # Will skip empty buckets -> If no num has that freq
        for num in buckets[i]:
            # Loop through the current num from the 
            # non-empty bucket and add them into the array 
            result.append(num)
            # stop when number of ints in the array matches k
            if len(result) == k:
                return result

    




        