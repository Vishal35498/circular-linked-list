# circular_linked_list.py
# Circular Linked List - Deletion at Beginning & End
# Data Structures and Algorithms Lab
# Author: Your Name
# GitHub: your-github-username

class Node:
    def __init__(self, data):
        self.data = data
        self.next = None


class CircularLinkedList:
    def __init__(self):
        self.head = None

    # Insert a node at the end of the circular linked list
    def insert(self, data):
        new_node = Node(data)
        if self.head is None:
            self.head = new_node
            new_node.next = self.head
        else:
            temp = self.head
            while temp.next != self.head:
                temp = temp.next
            temp.next = new_node
            new_node.next = self.head

    # Delete node from the beginning
    def delete_begin(self):
        if self.head is None:
            print("List is empty! Cannot delete.")
            return

        # Case 1: Only one node
        if self.head.next == self.head:
            print(f"Deleted: {self.head.data}")
            self.head = None
            return

        # Case 2: Multiple nodes
        last = self.head
        while last.next != self.head:
            last = last.next

        print(f"Deleted from beginning: {self.head.data}")
        last.next = self.head.next    # Last node points to new head
        self.head = self.head.next    # Update head

    # Delete node from the end
    def delete_end(self):
        if self.head is None:
            print("List is empty! Cannot delete.")
            return

        # Case 1: Only one node
        if self.head.next == self.head:
            print(f"Deleted: {self.head.data}")
            self.head = None
            return

        # Case 2: Multiple nodes
        temp = self.head
        prev = None
        while temp.next != self.head:
            prev = temp
            temp = temp.next

        print(f"Deleted from end: {temp.data}")
        prev.next = self.head   # Second last now points to head

    # Display the circular linked list
    def display(self):
        if self.head is None:
            print("Circular Linked List: (empty)")
            return

        print("Circular Linked List: ", end="")
        temp = self.head
        while True:
            print(temp.data, end=" → ")
            temp = temp.next
            if temp == self.head:
                break
        print("(head)\n")


# ————————————————
# Driver Code / Testing
# ————————————————
if __name__ == "__main__":
    cll = CircularLinkedList()

    print("=== Circular Linked List - Deletion Operations ===\n")

    # Inserting nodes
    cll.insert(10)
    cll.insert(20)
    cll.insert(30)
    cll.insert(40)
    cll.insert(50)

    print("After inserting 10, 20, 30, 40, 50:")
    cll.display()

    # Delete from beginning
    cll.delete_begin()
    print("After deleting from beginning:")
    cll.display()

    # Delete from end
    cll.delete_end()
    print("After deleting from end:")
    cll.display()

    # Delete again to test more cases
    cll.delete_begin()
    cll.delete_end()
    print("After more deletions:")
    cll.display()

    print("Lab Task Completed Successfully!")
