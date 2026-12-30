# 265. Count subarrays with given sum

[Open on takeUforward](https://takeuforward.org/practice/dsa/count-subarrays-with-given-sum)

Given an array of integers nums and an integer k, return the total **number of** **subarrays** whose sum equals to k.

### Example 1:

```
Input: nums = [1, 1, 1], k = 2
Output: 2
Explanation: In the given array [1, 1, 1], there are two subarrays that sum up to 2: [1, 1] and [1, 1]. Hence, the output is 2.
```

### Example 2:

```
Input: nums = [1, 2, 3], k = 3
Output: 2
Explanation: In the given array [1, 2, 3], there are two subarrays that sum up to 3: [1, 2] and [3]. Hence, the output is 2.
```

### Constraints:

- 1 &lt;= nums.length &lt;= 10<sup>5</sup>
- -1000 &lt;= nums[i] &lt;= 1000
- -10<sup>7</sup> &lt;= k &lt;= 10<sup>7</sup>
