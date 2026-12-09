class Solution:
    def containsNearbyDuplicate(self, nums: List[int], k: int) -> bool:
        """
        Given int arr nums, and int k

        if there are two distinct indices in the array where
        nums[i] == nums[j] and abs(i - j) <= k return true

        return false otherwise
        """
        seen = defaultdict(int)
        for i in range(len(nums)):
            if nums[i] in seen:
                if abs(i - seen[nums[i]]) <= k:
                    return True
            seen[nums[i]] = i
        return False