# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next
class Solution:
    def isPalindrome(self, head: ListNode | None) -> bool:
        lst=[]
        temp=head
        while temp!=None:
            lst.append(temp.val)
            temp=temp.next
        a=lst[::-1]
        if lst==a:
            return True
        else:
            return False
        
