# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next

class Solution:
    def reorderList(self, head: Optional[ListNode]) -> None:
        if not head or not head.next:
            return
        length = 0
        node=head
        while node is not None:
            length+=1
            node=node.next
        mid = length // 2
        if length % 2 != 0:
            mid=mid+1
        node=head
        for i in range(mid-1):
            node  = node.next
        prev=None
        curr=node.next
        node.next=None
        while curr:
            nxt = curr.next
            curr.next = prev
            prev=curr
            curr=nxt
        first=head
        fnext=head.next
        second=prev
        snext=prev.next
        processFirst = True
        while first and second:
            if processFirst:
                first.next=second
                first=fnext
                if fnext:
                    fnext=fnext.next
                processFirst=False
            else:
                second.next=first
                second=snext
                if snext:
                    snext=snext.next
                processFirst=True

        
            

        


        