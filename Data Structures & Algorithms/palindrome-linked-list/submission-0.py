# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next
class Solution:
    def isPalindrome(self, head: Optional[ListNode]) -> bool:
      arr_palindrome = []
      curr = head
      while curr:
        arr_palindrome.append(curr.val)
        curr = curr.next
      
      left, right = 0 , len(arr_palindrome) -1

      while left<right:
        if arr_palindrome[left] != arr_palindrome[right]:
          return False
        left +=1
        right -=1
      return True




        