class Solution:
    def twoSum(self, nums: List[int], target: int) -> List[int]:
        # Time complexity = O(n) and Space complexity = O(n)
        seen = {}
        for i, n in enumerate(nums):
            diff = target - n
            if diff in seen:
                return [seen[diff], i]
            seen[n] = i
        