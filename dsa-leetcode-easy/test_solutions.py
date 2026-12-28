import unittest
from solutions import *
class TestEasy(unittest.TestCase):
    def test_all(self):
        self.assertEqual(two_sum([2,7,11],9),[0,1])
        self.assertTrue(is_palindrome("A man, a plan, a canal: Panama"))
        self.assertEqual(max_profit([7,1,5,3,6,4]),5)
        self.assertTrue(contains_duplicate([1,2,1]))
        self.assertTrue(valid_anagram("anagram","nagaram"))
        self.assertEqual(binary_search([-1,0,3,5],3),2)
        self.assertEqual(reverse_string(list("abc")),list("cba"))
        self.assertEqual(fizz_buzz(5)[-1],"Buzz")
        self.assertEqual(single_number([4,1,2,1,2]),4)
        self.assertEqual(move_zeroes([0,1,0,3]),[1,3,0,0])
        self.assertTrue(valid_parentheses("()[]{}"))
        self.assertEqual(merge_sorted([1,3],[2,4]),[1,2,3,4])
        self.assertEqual(max_subarray([-2,1,-3,4,-1,2,1]),6)
        self.assertEqual(climb_stairs(5),8)
        self.assertEqual(first_unique_char("leetcode"),0)
        self.assertEqual(intersection([1,2,2,1],[2,2]),[2])
        self.assertEqual(missing_number([3,0,1]),2)
        self.assertEqual(majority_element([2,2,1,1,1,2,2]),2)
        g={1:[2,3],2:[4],3:[],4:[]}
        self.assertEqual(bfs_levels(g,1),[1,2,3,4])
        self.assertEqual(dfs_order(g,1),[1,2,4,3])
if __name__=="__main__": unittest.main()
