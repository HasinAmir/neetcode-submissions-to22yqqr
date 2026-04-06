class Solution:
    def isPalindrome(self, s: str) -> bool:
        new = ''.join(c.lower() for c in s if c.isalnum())
        return new == new[::-1]


if __name__ == "__main__":
    s = "A man, a plan, a canal: Panama"
    print(Solution().isPalindrome(s))