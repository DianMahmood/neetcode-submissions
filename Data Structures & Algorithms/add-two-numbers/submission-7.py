# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next

class Solution:
    def addTwoNumbers(self, l1: Optional[ListNode], l2: Optional[ListNode]) -> Optional[ListNode]:
        res = ListNode()
        l3 = res

        carry = 0
        while l1 or l2 or carry:
            dig1 = l1.val if l1 else 0
            dig2 = l2.val if l2 else 0

            sum = dig1 + dig2 + carry

            carry = sum // 10
            dig3 = sum % 10

            l3.next = ListNode(dig3)
            l3 = l3.next

            if l1:
                l1 = l1.next
            if l2:
                l2 = l2.next
        
        return res.next
