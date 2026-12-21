# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next

class Solution:
    def mergeTwoLists(self, list1: Optional[ListNode], list2: Optional[ListNode]) -> Optional[ListNode]:
        temp = ListNode()
        head = temp
        while list1 and list2:
            if list1.val > list2.val:
                Node = ListNode(list2.val)
                list2 = list2.next
            else:
                Node = ListNode(list1.val)
                list1 = list1.next
            temp.next = Node
            temp = Node
        while list1:
            Node = ListNode(list1.val)
            list1 = list1.next
            temp.next = Node
            temp = Node
        while list2:
            Node = ListNode(list2.val)
            list2 = list2.next
            temp.next = Node
            temp = Node
        return head.next
        
        