class ListNode:
    def __init__(self, val = 0, key = -1, next = None, prev = None):
        self.val = val
        self.key = key # will be used for deletion
        self.next = next
        self.prev = prev

# we'll map for the quick lookup
# we'll use the linkedlist for deletion of expired items
# always push the node to top when accesses, that way lru will always
# be on head and tail will the MRU, 
class LRUCache:

    def __init__(self, capacity: int):
        self.capacity = capacity
        self.tail = ListNode()
        self.head = ListNode()
        self.lookup = {}
        self.head.next = self.tail
        self.tail.prev = self.head

    def delete(self,node):
        node.next.prev = node.prev
        node.prev.next = node.next


    def addfront(self,node):
        last = self.tail.prev

        last.next = node
        node.prev = last
        self.tail.prev = node
        node.next = self.tail

       

    def forward(self,node):
        self.delete(node)
        self.addfront(node)

    # push node to forward = delete the node and add it to the front
    def get(self, key: int) -> int:
        node = self.lookup.get(key)
        if node is None:
            return -1
        self.forward(node)
        return node.val

    # if already exists than update the node value and the map
    #  and than forward than node
    # if the size of the map increased than remove from the ll and the map
    def put(self, key: int, val: int) -> None:
        node = self.lookup.get(key)
        if node:
            node.val = val
            self.forward(node)
        else:
            node = ListNode(val,key)  
            self.addfront(node)
            self.lookup[key] = node

        if len(self.lookup) > self.capacity:
            lru = self.head.next
            self.delete(lru)
            del self.lookup[lru.key]
            
            
