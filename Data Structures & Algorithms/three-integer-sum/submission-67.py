class Solution:
    def threeSum(self, nums: List[int]) -> List[List[int]]:
        # time complexity = O(n^2)
        # space complexity = O(n)
        res = []
        nums.sort()

        for i, a in enumerate(nums):
            # means all the remaining numbers are positive and we cant do anything to sum to 0
            if a > 0:
                break
            
            # skipping duplicated
            if i > 0 and a == nums[i - 1]:
                continue

            # gotta start ahead of a
            l, r = i + 1, len(nums) - 1
            while l < r:
                threeSum = nums[l] + nums[r] + a
                if threeSum > 0:
                    r -= 1
                elif threeSum < 0:
                    l += 1
                else:
                    res.append([a, nums[l], nums[r]])
                    l += 1
                    r -= 1
                    # skip duplicated for the left pointer
                    while nums[l] == nums[l - 1] and l < r:
                        l += 1
        return res


        