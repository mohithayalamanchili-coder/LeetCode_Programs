# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next
class Solution:
    def middleNode(self, head: ListNode | None) -> ListNode | None:
        # count the nodes
        count=0
        temp=head
        while temp!=None:
            temp=temp.next
            count+=1
        half=count//2
        # starting from the first node again
        temp=head
        for i in range(half):
            temp=temp.next
        return temp
        