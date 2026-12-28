# DSA / LeetCode Easy — Beginner Sheet

50 classic easy problems solved in Python, grouped by pattern. Built for interview prep: learn the pattern, not just the answer.

## How to access this project

```bash
git clone https://github.com/prajwal-sharma-cyber/Praji69.git
cd Praji69/dsa-leetcode-easy
python3 -m unittest test_solutions.py -v
```

No installs needed — Python 3 standard library only.
Sample output: `Ran 2 tests ... OK` (50 assertions inside).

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
|21|Plus One|Carry|O(n)|
|22|Remove Duplicates|Two pointers|O(n)|
|23|Search Insert|Binary search|O(log n)|
|24|Length Last Word|Scan end|O(n)|
|25|Roman to Integer|Map/subtract|O(n)|
|26|Longest Common Prefix|Shrink prefix|O(n*m)|
|27|Palindrome Number|Reverse half|O(log n)|
|28|Sqrt(x)|Binary search|O(log n)|
|29|Excel Column Title|Base-26|O(log n)|
|30|Happy Number|Cycle set|O(log n)|
|31|Isomorphic Strings|Mapping|O(n)|
|32|Word Pattern|Mapping|O(n)|
|33|Ransom Note|Counter|O(n+m)|
|34|Find Difference|Counter|O(n)|
|35|Intersection II|Counter|O(n+m)|
|36|Third Maximum|Distinct top-3|O(n)|
|37|Disappeared Numbers|Set|O(n)|
|38|Island Perimeter|Grid edges|O(n*m)|
|39|Max Consecutive Ones|Streak|O(n)|
|40|Assign Cookies|Greedy|O(n log n)|
|41|Lemonade Change|Greedy|O(n)|
|42|Backspace Compare|Stack|O(n+m)|
|43|Sort by Parity|Two pointers|O(n)|
|44|Squares Sorted Array|Two pointers|O(n)|
|45|Valid Mountain Array|Walk up/down|O(n)|
|46|Height Checker|Sort compare|O(n log n)|
|47|Even Digit Numbers|Digit count|O(n)|
|48|Replace Greatest Right|Scan right|O(n)|
|49|Check N Double Exist|Set|O(n)|
|50|Power of Two|Bit trick|O(1)|

## Study plan — accelerated (5 days, 10/day)

- Day 1: hash/set/counter (1,4,5,15,16,31,32,33,34,35)
- Day 2: two pointers + binary search (2,6,7,10,12,22,23,28,43,44)
- Day 3: arrays/greedy (3,13,18,21,36,37,39,40,41,45)
- Day 4: strings/stack/math (8,9,11,17,24,25,26,27,29,30)
- Day 5: DP/graphs/mixed (14,19,20,38,42,46,47,48,49,50), then redo misses timed

Slower option: same days spread over 2 weeks, 5/day.

Each solution in `solutions.py` has the idea + complexity in its docstring.
