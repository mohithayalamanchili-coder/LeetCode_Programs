# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next
class Solution:
    def reverseList(self, head: ListNode | None) -> ListNode | None:
        lst=[]
        temp=head
        while temp!=None:
            lst.append(temp.val)
            temp=temp.next
        a=lst[::-1]
        temp1=head
        i=0
        while temp1!=None:
            temp1.val=a[i]
            i+=1
            temp1=temp1.next
        return head

        
         
    

