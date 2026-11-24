# 206. Reverse Linked List (Easy)
# Approach: Walk the list once, flipping each node's next pointer so it points
#           at the previous node instead of the following one.
# Key trick: Save current.next before flipping, otherwise the rest of the list is lost.
# Time: O(n)  Space: O(1)
# Edge cases: empty list (returns None), single node (returns itself)

# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next
class Solution:
    def reverseList(self, head: ListNode | None) -> ListNode | None:
        current = head
        prev = None
        while current != None:
            nxt = current.next
            current.next = prev
            prev = current
            current = nxt
        return prev
