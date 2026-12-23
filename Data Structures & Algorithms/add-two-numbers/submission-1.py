# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next

class Solution:
    def addTwoNumbers(self, l1: Optional[ListNode], l2: Optional[ListNode]) -> Optional[ListNode]:
        dummy = ListNode()
        temp = dummy
        carry = 0
        while l1 and l2:
            num = l1.val + l2.val + carry
            if num > 9:
                num = num % 10
                carry = 1
            else:
                carry = 0
            node = ListNode(num)
            dummy.next = node
            dummy = node
            l1 = l1.next
            l2 = l2.next
        while l1:
            num = l1.val + carry
            if num > 9:
                num = num % 10
                carry = 1
            else:
                carry = 0
            node = ListNode(num)
            dummy.next = node
            dummy = node
            l1 = l1.next
        while l2:
            num = l2.val + carry
            if num > 9:
                num = num % 10
                carry = 1
            else:
                carry = 0
            node = ListNode(num)
            dummy.next = node
            dummy = node
            l2 = l2.next
        if carry > 0:
            node = ListNode(carry)
            dummy.next = node
            dummy = node
        return temp.next
        
