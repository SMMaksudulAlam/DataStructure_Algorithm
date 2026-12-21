# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next
class Solution:
    def removeNodes(self, head: ListNode | None) -> ListNode | None:
        def rev(head):
            prev = None
            cur = head
            while(cur != None):
                nxt = cur.next
                cur.next = prev
                prev = cur
                cur = nxt
            return prev
        
        head = rev(head)
        cur = head
        
        while(cur != None):
            nxt = cur.next
            cur.next = None
            val = cur.val

            while(nxt != None and nxt.val < val):
                nxt = nxt.next
            
            cur.next = nxt
            cur = cur.next
        
        head = rev(head)
        return head
