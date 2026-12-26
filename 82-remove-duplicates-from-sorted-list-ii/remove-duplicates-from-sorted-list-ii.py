# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next

class Solution:
    def deleteDuplicates(self, head: ListNode | None) -> ListNode | None:
        dummy = ListNode(0, head)
        prev = dummy
        curr = head

        while curr:
            # Detect the start of a duplicate run
            if curr.next and curr.val == curr.next.val:
                dup_val = curr.val
                while curr and curr.val == dup_val:
                    curr = curr.next
                # Skip all nodes with dup_val
                prev.next = curr
            else:
                prev = curr
                curr = curr.next

        return dummy.next

        