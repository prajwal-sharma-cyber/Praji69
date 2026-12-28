"""Beginner DSA / LeetCode Easy solutions in Python.
Each function: idea, time, space in docstring.
"""
from collections import Counter, deque

def two_sum(nums, target):
    """Hash map. O(n) time, O(n) space."""
    seen={}
    for i,n in enumerate(nums):
        if target-n in seen: return [seen[target-n], i]
        seen[n]=i
    return []

def is_palindrome(s):
    """Two pointers, alphanumeric only. O(n), O(1)."""
    l,r=0,len(s)-1
    while l<r:
        while l<r and not s[l].isalnum(): l+=1
        while l<r and not s[r].isalnum(): r-=1
        if s[l].lower()!=s[r].lower(): return False
        l+=1; r-=1
    return True

def max_profit(prices):
    """Track min price. O(n), O(1)."""
    best=0; low=float('inf')
    for p in prices:
        low=min(low,p); best=max(best,p-low)
    return best

def contains_duplicate(nums):
    """Set. O(n), O(n)."""
    return len(set(nums))!=len(nums)

def valid_anagram(s,t):
    """Counter. O(n), O(1) alphabet."""
    return Counter(s)==Counter(t)

def binary_search(nums,target):
    """O(log n), O(1)."""
    l,r=0,len(nums)-1
    while l<=r:
        m=(l+r)//2
        if nums[m]==target: return m
        if nums[m]<target: l=m+1
        else: r=m-1
    return -1

def reverse_string(s):
    """In-place list reverse. O(n), O(1)."""
    l,r=0,len(s)-1
    while l<r:
        s[l],s[r]=s[r],s[l]; l+=1; r-=1
    return s

def fizz_buzz(n):
    """O(n), O(n)."""
    out=[]
    for i in range(1,n+1):
        out.append('FizzBuzz' if i%15==0 else 'Fizz' if i%3==0 else 'Buzz' if i%5==0 else str(i))
    return out

def single_number(nums):
    """XOR cancels pairs. O(n), O(1)."""
    x=0
    for n in nums: x^=n
    return x

def move_zeroes(nums):
    """Two pointers in-place. O(n), O(1)."""
    w=0
    for n in nums:
        if n!=0:
            nums[w]=n; w+=1
    for i in range(w,len(nums)): nums[i]=0
    return nums

def valid_parentheses(s):
    """Stack. O(n), O(n)."""
    pairs={')':'(',']':'[','}':'{'}; stack=[]
    for c in s:
        if c in '([{': stack.append(c)
        elif not stack or stack.pop()!=pairs[c]: return False
    return not stack

def merge_sorted(a,b):
    """Two pointers. O(n+m), O(n+m)."""
    i=j=0; out=[]
    while i<len(a) and j<len(b):
        if a[i]<=b[j]: out.append(a[i]); i+=1
        else: out.append(b[j]); j+=1
    return out+a[i:]+b[j:]

def max_subarray(nums):
    """Kadane. O(n), O(1)."""
    best=cur=nums[0]
    for n in nums[1:]:
        cur=max(n,cur+n); best=max(best,cur)
    return best

def climb_stairs(n):
    """Fibonacci DP. O(n), O(1)."""
    a,b=1,1
    for _ in range(n): a,b=b,a+b
    return a

def first_unique_char(s):
    """Counter + scan. O(n), O(1)."""
    c=Counter(s)
    for i,ch in enumerate(s):
        if c[ch]==1: return i
    return -1

def intersection(a,b):
    """Sets. O(n+m), O(n)."""
    return sorted(set(a)&set(b))

def missing_number(nums):
    """Sum formula. O(n), O(1)."""
    n=len(nums); return n*(n+1)//2-sum(nums)

def majority_element(nums):
    """Boyer-Moore vote. O(n), O(1)."""
    cand=None; count=0
    for n in nums:
        if count==0: cand=n
        count+=1 if n==cand else -1
    return cand

def bfs_levels(graph,start):
    """Breadth-first order. O(V+E)."""
    seen={start}; q=deque([start]); out=[]
    while q:
        node=q.popleft(); out.append(node)
        for nb in graph.get(node,[]):
            if nb not in seen:
                seen.add(nb); q.append(nb)
    return out

def dfs_order(graph,start):
    """Iterative DFS. O(V+E)."""
    seen=set(); stack=[start]; out=[]
    while stack:
        node=stack.pop()
        if node in seen: continue
        seen.add(node); out.append(node)
        stack.extend(reversed(graph.get(node,[])))
    return out
