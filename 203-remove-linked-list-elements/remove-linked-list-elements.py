# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next
class Solution:
    def removeElements(self, head: ListNode | None, val: int) -> ListNode | None:
        temp=head
        if temp!=None and temp.next==None:
            if temp.val==val:
                head=None
                return head
        while temp!=None and temp.next!=None:
            if head==None:
                return head
            elif head.val==val:
                head=head.next

            elif temp.next.val==val:
                temp.next=temp.next.next
            else:
                temp=temp.next
        return head