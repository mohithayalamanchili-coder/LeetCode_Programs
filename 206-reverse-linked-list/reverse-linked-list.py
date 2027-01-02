# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next
class Solution:
    def reverseList(self, head: ListNode | None) -> ListNode | None:
        # Head Recursion
        if head is None or head.next is None:
            return head
        newHead=self.reverseList(head.next) # recursive call
        # work after recursive call
        head.next.next=head
        head.next=None
        return newHead