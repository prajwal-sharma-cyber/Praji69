# DSA / LeetCode Easy — Beginner Sheet

20 classic easy problems solved in Python, grouped by pattern. Built for interview prep: learn the pattern, not just the answer.

## How to access this project

```bash
git clone https://github.com/prajwal-sharma-cyber/Praji69.git
cd Praji69/dsa-leetcode-easy
python3 -m unittest test_solutions.py -v
```

No installs needed — Python 3 standard library only.
Sample output: `Ran 1 test ... OK` (20 assertions inside).

## The sheet

| # | Problem | Pattern | Time |
|---|---------|---------|------|
|1|Two Sum|Hash map|O(n)|
|2|Valid Palindrome|Two pointers|O(n)|
|3|Best Time to Buy/Sell Stock|Track minimum|O(n)|
|4|Contains Duplicate|Set|O(n)|
|5|Valid Anagram|Counter|O(n)|
|6|Binary Search|Divide & conquer|O(log n)|
|7|Reverse String|Two pointers|O(n)|
|8|Fizz Buzz|Modulo|O(n)|
|9|Single Number|XOR|O(n)|
|10|Move Zeroes|Two pointers|O(n)|
|11|Valid Parentheses|Stack|O(n)|
|12|Merge Sorted Arrays|Two pointers|O(n+m)|
|13|Maximum Subarray|Kadane DP|O(n)|
|14|Climbing Stairs|Fibonacci DP|O(n)|
|15|First Unique Character|Counter|O(n)|
|16|Intersection of Arrays|Sets|O(n+m)|
|17|Missing Number|Sum formula|O(n)|
|18|Majority Element|Boyer-Moore|O(n)|
|19|BFS Traversal|Queue|O(V+E)|
|20|DFS Traversal|Stack|O(V+E)|

## Study plan

- Week 1: hash map, set, counter (1,4,5,15,16)
- Week 2: two pointers (2,7,10,12)
- Week 3: stack, binary search, Kadane (6,11,13)
- Week 4: DP basics + graphs (14,19,20), redo all timed

Each solution in `solutions.py` has the idea + complexity in its docstring.
