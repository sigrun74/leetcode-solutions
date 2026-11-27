# 21. Merge Two Sorted Lists (Easy)
# Approach: dummy node plus a tail pointer. Repeatedly attach the smaller
# head of the two lists to tail, then advance that list and tail.
# When one list runs out, attach the remainder of the other.
# Time: O(n + m)   Space: O(1)

class Solution:
    def mergeTwoLists(self, list1: ListNode | None, list2: ListNode | None) -> ListNode | None:
        dummy = ListNode()
        tail = dummy
        while list1 and list2:
            if list1.val > list2.val:
                tail.next = list2
                list2 = list2.next
            else:
                tail.next = list1
                list1 = list1.next
            tail = tail.next
        tail.next = list1 or list2
        return dummy.next
