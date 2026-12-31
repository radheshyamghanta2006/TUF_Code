# 393. Binary Subarrays With Sum

[Open on takeUforward](https://takeuforward.org/practice/dsa/binary-subarrays-with-sum)

Given a binary array nums and an integer goal. Return the **number** of **non-empty subarrays**with a sum goal.

A subarray is a continuous part of the array.

### Example 1:

```
Input : nums = [1, 1, 0, 1, 0, 0, 1] , goal = 3
Output : 4
Explanation : The subarray with sum 3 are
[1, 1, 0, 1]
[1, 1, 0, 1, 0]
[1, 1, 0, 1, 0, 0]
[1, 0, 1, 0, 0, 1].
```

### Example 2:

```
Input : nums = [0, 0, 0, 0, 1] , goal = 0
Output : 10
Explanation : Some of the subarray with sum 0 are
[0]
[0, 0]
[0, 0, 0]
[0, 0, 0, 0]
```

### Example 3:

```
Input : nums = [1, 0, 1, 0, 1], goal = 2
```

### Constraints:

- 1 &lt;= nums.length &lt;= 3\*10<sup>4</sup>
- 0 &lt;= goal &lt;= nums.length
- *nums* consist of only 0 and 1.
