"""
LeetCode 125. Valid Palindrome
https://leetcode.com/problems/valid-palindrome/

მიდგომა: Two pointers — ვტოვებთ არა-ალფანუმერულ სიმბოლოებს, ვადარებთ lower()-ით
დრო: O(n) | მეხსიერება: O(1)
"""


class Solution:
    def isPalindrome(self, s: str) -> bool:
        left, right = 0, len(s) - 1
        while left < right:
            if not s[left].isalnum():
                left += 1
            elif not s[right].isalnum():
                right -= 1
            elif s[left].lower() != s[right].lower():
                return False
            else:
                left += 1
                right -= 1
        return True


if __name__ == "__main__":
    tests = [
        ("A man, a plan, a canal: Panama", True),
        ("race a car", False),
        (" ", True),
        ("0P", False),
    ]
    for s, expected in tests:
        result = Solution().isPalindrome(s)
        print(repr(s), "->", result, "✅" if result == expected else "❌")
