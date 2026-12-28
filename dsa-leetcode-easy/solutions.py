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

def plus_one(digits):
    """Carry from right. O(n), O(1)."""
    for i in range(len(digits)-1,-1,-1):
        if digits[i]<9:
            digits[i]+=1; return digits
        digits[i]=0
    return [1]+digits

def remove_duplicates(nums):
    """Two pointers, returns new length. O(n), O(1)."""
    if not nums: return 0
    w=1
    for n in nums[1:]:
        if n!=nums[w-1]:
            nums[w]=n; w+=1
    return w

def search_insert(nums,target):
    """Binary search lower bound. O(log n), O(1)."""
    l,r=0,len(nums)
    while l<r:
        m=(l+r)//2
        if nums[m]<target: l=m+1
        else: r=m
    return l

def length_of_last_word(s):
    """Scan from end. O(n), O(1)."""
    i=len(s)-1
    while i>=0 and s[i]==' ': i-=1
    n=0
    while i>=0 and s[i]!=' ':
        n+=1; i-=1
    return n

def roman_to_int(s):
    """Subtract when smaller before larger. O(n), O(1)."""
    v={'I':1,'V':5,'X':10,'L':50,'C':100,'D':500,'M':1000}; total=0
    for i,ch in enumerate(s):
        if i+1<len(s) and v[ch]<v[s[i+1]]: total-=v[ch]
        else: total+=v[ch]
    return total

def longest_common_prefix(strs):
    """Shrink prefix. O(n*m), O(1)."""
    if not strs: return ''
    p=strs[0]
    for s in strs[1:]:
        while not s.startswith(p):
            p=p[:-1]
            if not p: return ''
    return p

def is_palindrome_number(x):
    """Reverse half. O(log n), O(1)."""
    if x<0 or (x%10==0 and x!=0): return False
    rev=0
    while x>rev:
        rev=rev*10+x%10; x//=10
    return x==rev or x==rev//10

def my_sqrt(x):
    """Binary search. O(log n), O(1)."""
    l,r=0,x
    while l<=r:
        m=(l+r)//2
        if m*m<=x<(m+1)*(m+1): return m
        if m*m<x: l=m+1
        else: r=m-1
    return r

def convert_to_title(n):
    """Base-26 with 1-index. O(log n), O(log n)."""
    out=[]
    while n:
        n-=1; out.append(chr(65+n%26)); n//=26
    return ''.join(reversed(out))

def is_happy(n):
    """Cycle detection with set. O(log n) steps."""
    seen=set()
    while n!=1 and n not in seen:
        seen.add(n); n=sum(int(d)**2 for d in str(n))
    return n==1

def is_isomorphic(s,t):
    """Two-way mapping. O(n), O(1)."""
    return len(s)==len(t) and len(set(zip(s,t)))==len(set(s))==len(set(t))

def word_pattern(pattern,s):
    """Mapping pattern to words. O(n), O(n)."""
    w=s.split()
    return len(pattern)==len(w) and len(set(zip(pattern,w)))==len(set(pattern))==len(set(w))

def can_construct(ransom,magazine):
    """Counter subtraction. O(n+m)."""
    return not (Counter(ransom)-Counter(magazine))

def find_the_difference(s,t):
    """Counter diff. O(n)."""
    return list((Counter(t)-Counter(s)).elements())[0]

def intersect(a,b):
    """Counter intersection with duplicates. O(n+m)."""
    return list((Counter(a)&Counter(b)).elements())

def third_max(nums):
    """Top three distinct. O(n), O(1)."""
    vals=sorted(set(nums),reverse=True)
    return vals[2] if len(vals)>=3 else vals[0]

def find_disappeared_numbers(nums):
    """Set difference. O(n), O(n)."""
    return sorted(set(range(1,len(nums)+1))-set(nums))

def island_perimeter(grid):
    """Count land edges. O(n*m), O(1)."""
    total=0
    for i,row in enumerate(grid):
        for j,v in enumerate(row):
            if v:
                total+=4
                if i and grid[i-1][j]: total-=2
                if j and row[j-1]: total-=2
    return total

def find_max_consecutive_ones(nums):
    """Running streak. O(n), O(1)."""
    best=cur=0
    for n in nums:
        cur=cur+1 if n else 0; best=max(best,cur)
    return best

def find_content_children(g,s):
    """Greedy sorted. O(n log n)."""
    g.sort(); s.sort(); i=j=0
    while i<len(g) and j<len(s):
        if s[j]>=g[i]: i+=1
        j+=1
    return i

def lemonade_change(bills):
    """Greedy change. O(n), O(1)."""
    five=ten=0
    for b in bills:
        if b==5: five+=1
        elif b==10:
            if not five: return False
            five-=1; ten+=1
        else:
            if ten and five: ten-=1; five-=1
            elif five>=3: five-=3
            else: return False
    return True

def backspace_compare(s,t):
    """Build with stack. O(n+m)."""
    def build(x):
        out=[]
        for c in x:
            if c=='#':
                if out: out.pop()
            else: out.append(c)
        return ''.join(out)
    return build(s)==build(t)

def sort_array_by_parity(nums):
    """Two pointers. O(n), O(1)."""
    l,r=0,len(nums)-1
    while l<r:
        if nums[l]%2==0: l+=1
        elif nums[r]%2==1: r-=1
        else: nums[l],nums[r]=nums[r],nums[l]; l+=1; r-=1
    return nums

def sorted_squares(nums):
    """Two pointers from ends. O(n), O(n)."""
    l,r=0,len(nums)-1; out=[0]*len(nums)
    for i in range(len(nums)-1,-1,-1):
        if abs(nums[l])>abs(nums[r]): out[i]=nums[l]**2; l+=1
        else: out[i]=nums[r]**2; r-=1
    return out

def valid_mountain_array(arr):
    """Walk up then down. O(n), O(1)."""
    i=0; n=len(arr)
    while i+1<n and arr[i]<arr[i+1]: i+=1
    if i==0 or i==n-1: return False
    while i+1<n and arr[i]>arr[i+1]: i+=1
    return i==n-1

def height_checker(heights):
    """Compare sorted. O(n log n)."""
    return sum(a!=b for a,b in zip(heights,sorted(heights)))

def find_numbers_even_digits(nums):
    """Digit count. O(n)."""
    return sum(len(str(n))%2==0 for n in nums)

def replace_elements(arr):
    """Scan from right. O(n), O(n)."""
    out=[-1]*len(arr); best=-1
    for i in range(len(arr)-1,-1,-1):
        out[i]=best; best=max(best,arr[i])
    return out

def check_if_exist(arr):
    """Set lookup double/half. O(n), O(n)."""
    seen=set()
    for n in arr:
        if 2*n in seen or (n%2==0 and n//2 in seen): return True
        seen.add(n)
    return False

def is_power_of_two(n):
    """Bit trick. O(1)."""
    return n>0 and n&(n-1)==0
