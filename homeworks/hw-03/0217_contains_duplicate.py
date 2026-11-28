"""
LeetCode 217. Contains Duplicate
https://leetcode.com/problems/contains-duplicate/

მიდგომა: set — თუ რიცხვი უკვე ვნახეთ, დუბლიკატია
დრო: O(n) | მეხსიერება: O(n)
"""


class Solution:
    def containsDuplicate(self, nums: list[int]) -> bool:
        seen: set[int] = set()
        for n in nums:
            if n in seen:
                return True
            seen.add(n)
        return False

    # ალტერნატივა: nums.sort() და მეზობლების შედარება — O(n log n) / O(1)


if __name__ == "__main__":
    tests = [
        ([1, 2, 3, 1], True),
        ([1, 2, 3, 4], False),
        ([1, 1, 1, 3, 3, 4, 3, 2, 4, 2], True),
    ]
    for nums, expected in tests:
        result = Solution().containsDuplicate(nums)
        print(nums, "->", result, "✅" if result == expected else "❌")
