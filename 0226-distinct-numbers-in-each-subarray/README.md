# 226. Distinct Numbers in Each Subarray

[Open on takeUforward](https://takeuforward.org/practice/dsa/distinct-numbers-in-each-subarray)

Given an integer array nums and an integer **k**, construct an array ans of size **n-k+1** where ans[i] represents the number of distinct numbers in the subarray **nums[i:i+k-1] = [nums[i], nums[i+1], ..., nums[i+k-1]]**.

Return the array ans.

### Example 1:

```
Input: nums = [1,2,3,2,2,1,3], k = 3
Output: [3,2,2,2,3]
Explanation: The number of distinct elements in each subarray goes as follows:
- nums[0:2] = [1,2,3] so ans[0] = 3
- nums[1:3] = [2,3,2] so ans[1] = 2
- nums[2:4] = [3,2,2] so ans[2] = 2
- nums[3:5] = [2,2,1] so ans[3] = 2
- nums[4:6] = [2,1,3] so ans[4] = 3
```

### Constraints:

- 1 &lt;= k &lt;= nums.length &lt;= 10<sup>5</sup>
- 1 &lt;= nums[i] &lt;= 10<sup>5</sup>
