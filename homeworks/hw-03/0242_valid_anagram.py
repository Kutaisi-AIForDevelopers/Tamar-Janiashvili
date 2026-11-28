"""
LeetCode 242. Valid Anagram
https://leetcode.com/problems/valid-anagram/

მიდგომა: Counting — dict-ში ვითვლით s-ის ასოებს, t-ით ვაკლებთ
დრო: O(n) | მეხსიერება: O(1) (მაქს. 26 ასო)
"""


class Solution:
    def isAnagram(self, s: str, t: str) -> bool:
        if len(s) != len(t):
            return False
        count: dict[str, int] = {}
        for ch in s:
            count[ch] = count.get(ch, 0) + 1
        for ch in t:
            if count.get(ch, 0) == 0:
                return False
            count[ch] -= 1
        return True


if __name__ == "__main__":
    tests = [
        (("anagram", "nagaram"), True),
        (("rat", "car"), False),
        (("a", "ab"), False),
    ]
    for (s, t), expected in tests:
        result = Solution().isAnagram(s, t)
        print(s, t, "->", result, "✅" if result == expected else "❌")
