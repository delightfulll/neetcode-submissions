#need to make a node class
class ListNode:
    #constructor for the node
    def __init__(self, val, nextNode = None):
        self.val = val
        self.next = nextNode

class LinkedList:
    #constructor for the dummy node makes it so that we have
    #a node to deal with
    def __init__(self):
        self.head = ListNode(-1)
        #tail points at dummy node at first
        self.tail = self.head
        
    
    def get(self, index: int) -> int:
        #ignore dummy node because it will always exist
        curr = self.head.next
        #keep track of the index
        i = 0
        while curr:
            if i == index:
                return curr.val 

            i += 1
            curr = curr.next
        #not found and the index is null
        return -1


    def insertHead(self, val: int) -> None:
        #make the new node intialized to val
        new_node = ListNode(val)
        #make the new node next point to the node after the dummy node 
        #we want the newnode to be the new head
        #head is defined as the dummy node
        new_node.next = self.head.next
        self.head.next = new_node
        #move tail from pointing to dummy node
        #check if the new_node is the tail first by checking if its null
        if not new_node.next:
            self.tail = new_node

    def insertTail(self, val: int) -> None:
        #make it point to new node
        #the new node already points to null, so no need to check if it is null
        self.tail.next = ListNode(val)
        #move the tail pointer 
        self.tail = self.tail.next

    def remove(self, index: int) -> bool:
        #when we remove a node, we need a reference to the pointer before
        #we point that to the dummy node
        curr = self.head
        i = 0
        #we need to make sure that the node we want has an accesable pointer before and after
        while i < index and curr: #checks if the node even exists 
            # we reach the node
            i += 1
            curr = curr.next

        #check if the node before the index even exists
        #cur is the node before the target node
        #curr.next is the target node
         #what if we deleted the tail node and we have to update tail as well
        if curr and curr.next:
            if curr.next == self.tail:
                #setting the tail equal to the node
                #before the tail node deleted
                self.tail = curr
            curr.next = curr.next.next
            return True


        #the node doesn't exist in the first place
        return False
            

                
    def getValues(self) -> List[int]:
        res = []
        #make it point to the dummy node after the vals
        cur = self.head.next
        #loop through linked list and print the val of each node
        while cur != None:
            res.append(cur.val)
            cur = cur.next

        return res

