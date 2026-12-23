"""
# Definition for a Node.
class Node:
    def __init__(self, x: int, next: 'Node' = None, random: 'Node' = None):
        self.val = int(x)
        self.next = next
        self.random = random
"""

class Solution:
    def copyRandomList(self, head: 'Optional[Node]') -> 'Optional[Node]':
        nodidx = defaultdict(int)
        temp = head
        i = 0
        # preparing the idx map
        while temp: 
            nodidx[temp] = i
            temp = temp.next
            i += 1
        temp = head
        nums = []
        dummy = Node(0)
        temp2 = dummy
        temp3 = dummy 
        # creating the duplicate list without random
        while temp:
            node = Node(temp.val)
            dummy.next = node
            dummy = node
            nums.append(node)
            temp = temp.next
        # filling random pointer
        temp2 = temp2.next
        while temp2 and head:
            if head.random:
                idx = nodidx[head.random]
                temp2.random = nums[idx]
            temp2 = temp2.next
            head = head.next
        return temp3.next

