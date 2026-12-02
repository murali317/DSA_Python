class Solution:
    def isPalindrome(self, x: int) -> bool:
        # time - O(n) space - O(n)
        # s = str(x)
        # return s == s[::-1]

        # time - O(n) space - O(1)
        # INTUITION - We can extract each digit from the end and check it with the original
        reversed_num = 0
        original = x
        while x > 0:
            reversed_num = (reversed_num * 10) + (x % 10)
            x //= 10
        return reversed_num == original