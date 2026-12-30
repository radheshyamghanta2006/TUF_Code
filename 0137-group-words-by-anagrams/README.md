# 137.  Group Words by Anagrams

[Open on takeUforward](https://takeuforward.org/practice/dsa/group-words-by-anagrams)

Given an array of strings strs, group the words that are anagrams of each other.

An anagram is a word formed by rearranging the letters of another word using all the original letters exactly once. You may return the groups in any order.

### Example 1:

```
Input: strs = ["race", "care", "acre", "bake", "beak", "keep"]
Output: [["race", "care", "acre"], ["bake", "beak"], ["keep"]]
Explanation:
"race", "care", and "acre" are anagrams and can be rearranged to form each other.
"bake" and "beak" are anagrams and form another group.
"keep" does not have any anagrams in the list and forms its own group.
```

### Example 2:

```
Input: strs = ["bob", "obb", "boo", "oob", "bbo"]
Output: [["bob", "obb", "bbo"], ["boo", "oob"]]
Explanation:
"bob", "obb", and "bbo" are anagrams and can be rearranged to form each other.
"boo" and "oob" are anagrams and form another group.
```

### Constraints:

- 1 &lt;= strs.length &lt;= 10<sup>4</sup>
- 0 &lt;= strs[i].length &lt;= 100
