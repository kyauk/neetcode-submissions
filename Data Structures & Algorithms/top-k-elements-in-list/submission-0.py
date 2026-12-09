class Solution:
    def topKFrequent(self, nums: List[int], k: int) -> List[int]:
        """
        Turn it into a hashmap where you have frequencies of each number, want the top to be max?
        
        """

            
        count = {}
        for num in nums:
            count[num] = 1 + count.get(num, 0)

        arr = []
        for num, cnt in count.items():
            arr.append([cnt, num])
        arr.sort()

        res = []
        while len(res) < k:
            res.append(arr.pop()[1])
        return res