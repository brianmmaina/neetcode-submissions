class Solution:
    def twoSum(self, numbers: List[int], target: int) -> List[int]:
        # time complexity = O(n)
        # space = O(1)
        l = 0
        r = len(numbers) - 1

        while l < r:
            current = numbers[l] + numbers[r]
            if current == target:
                # we return the index +1 since we want the solution 1 indexed instead of the default python zero-indexed
                return [l + 1, r + 1]
            
            elif current > target:
                r -= 1
            
            else:
                l += 1
        
                
        