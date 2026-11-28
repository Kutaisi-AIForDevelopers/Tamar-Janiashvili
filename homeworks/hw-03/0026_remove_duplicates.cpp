// LeetCode 26. Remove Duplicates from Sorted Array
// https://leetcode.com/problems/remove-duplicates-from-sorted-array/
//
// მიდგომა: Two pointers (slow k / fast i), in-place
// დრო: O(n) | მეხსიერება: O(1)
// vector<int>& — reference: ფუნქცია ცვლის თავდაპირველ მასივს და არა ასლს.

#include <iostream>
#include <vector>
using namespace std;

class Solution {
public:
    int removeDuplicates(vector<int>& nums) {
        int k = 1;
        for (int i = 1; i < (int)nums.size(); i++) {
            if (nums[i] != nums[i - 1]) {
                nums[k] = nums[i];
                k++;
            }
        }
        return k;
    }
};

int main() {
    vector<vector<int>> tests = {{1, 1, 2}, {0, 0, 1, 1, 1, 2, 2, 3, 3, 4}, {7}};
    vector<vector<int>> expected = {{1, 2}, {0, 1, 2, 3, 4}, {7}};
    for (size_t t = 0; t < tests.size(); t++) {
        int k = Solution().removeDuplicates(tests[t]);
        vector<int> got(tests[t].begin(), tests[t].begin() + k);
        cout << "k = " << k << (got == expected[t] ? " ✅" : " ❌") << endl;
    }
    return 0;
}
