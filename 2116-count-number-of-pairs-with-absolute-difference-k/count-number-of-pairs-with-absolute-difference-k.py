class Solution:
    def countKDifference(self, nums: list[int], k: int) -> int:
        # BRUTE FORCE - Checking each pair, comparing each element with every other element
        # time - O(n^2) space - O(1)
        c = 0
        for i in range(len(nums)):
            for j in range(i+1, len(nums)):
                if abs(nums[j]-nums[i]) == k:
                    c += 1
        return c