"""
LeetCode 26. Remove Duplicates from Sorted Array
https://leetcode.com/problems/remove-duplicates-from-sorted-array/

მიდგომა: Two pointers (slow k / fast i) — მასივი დალაგებულია, ახალ რიცხვს k-ურ ადგილზე ვწერთ
დრო: O(n) | მეხსიერება: O(1)
"""


class Solution:
    def removeDuplicates(self, nums: list[int]) -> int:
        k = 1
        for i in range(1, len(nums)):
            if nums[i] != nums[i - 1]:
                nums[k] = nums[i]
                k += 1
        return k


if __name__ == "__main__":
    tests = [
        ([1, 1, 2], [1, 2]),
        ([0, 0, 1, 1, 1, 2, 2, 3, 3, 4], [0, 1, 2, 3, 4]),
        ([7], [7]),
    ]
    for nums, expected in tests:
        k = Solution().removeDuplicates(nums)
        print(nums[:k], "k =", k, "✅" if nums[:k] == expected else "❌")
