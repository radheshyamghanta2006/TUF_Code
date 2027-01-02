# 342. Count number of Nice subarrays

[Open on takeUforward](https://takeuforward.org/practice/dsa/count-number-of-nice-subarrays)

Given an array nums and an integer k. An array is called nice if and only if it contains k odd numbers. Find the **number** of **nice subarrays** in the given array nums.

A subarray is continuous part of the array.

### Example 1:

```
Input : nums = [1, 1, 2, 1, 1] , k = 3
Output : 2
Explanation : The subarrays with three odd numbers are
[1, 1, 2, 1]
[1, 2, 1, 1]
```

### Example 2:

```
Input : nums = [4, 8, 2] , k = 1
Output : 0
Explanation : The array does not contain any odd number.
```

### Constraints:

- 1 &lt;= nums.length &lt;= 5\*10<sup>4</sup>
- 1 &lt;= nums[i] &lt;= 10<sup>5</sup>
- 1 &lt;= k &lt;= nums.length
