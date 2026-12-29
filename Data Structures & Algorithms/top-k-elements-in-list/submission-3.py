class Solution:
    def topKFrequent(self, nums: List[int], k: int) -> List[int]:
        # high level: 1.) count each number in a hashmap, 2.) use count as an idex into a bucket array 3.) store list of numbers in each bucket, 4.) scan buckets in reverse order and collect numbers until you havae k

        seen = defaultdict(int)
        res = []
        cnt = 0
        for num in nums:
            seen[num] += 1
        bucket = [[] for _ in range(len(nums) + 1)]
        for key in seen:
            freq = seen[key]
            bucket[freq].append(key)

        for cand in reversed(bucket):
            if len(cand) != 0:
                for num in cand:
                    res.append(num)
                    cnt+= 1
                    if cnt == k:
                        return res
        return res


