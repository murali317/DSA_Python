class Solution:
    def countKDifference(self, nums: list[int], k: int) -> int:
        # BRUTE FORCE - Checking each pair, comparing each element with every other element
        # time - O(n^2) space - O(1)
        # c = 0
        # for i in range(len(nums)):
        #     for j in range(i+1, len(nums)):
        #         if abs(nums[j]-nums[i]) == k:
        #             c += 1
        # return c

        # INTUITION - Let's trade memory for speed by taking a hashmap to remember numbers we've already seen as we walk through nums once.
        # time - O(n) space - O(n) but only for this problem constraint is 1 <= nums[i] <= 100 so space could be O(1) 
        hash = defaultdict(int)
        c = 0
        for i in nums:
            if i-k in hash:
                c += hash[i-k]
            if i+k in hash:
                c += hash[i+k]
            hash[i] += 1
        return c

