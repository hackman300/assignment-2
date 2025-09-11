class Node:
    def __init__(self, name):
        self.name = name
        self.next = None

class LinkedList:
    def __init__(self):
        self.head = None
    
    def contains(self, name):
        current = self.head
        while current:
            if current.name == name:
                return True
            current = current.next
        return False
    
    def add_front(self, name):
        if self.contains(name):
            return f"{name} is already in the waitlist"
        new_node = Node(name)
        new_node.next = self.head
        self.head = new_node
        return f"{name} added to the front of the waitlist"
    
    def add_end(self, name):
        if self.contains(name):
            return f"{name} is already in the waitlist"
        new_node = Node(name)
        if not self.head:
            self.head = new_node
            return f"{name} added to the end of the waitlist"
        
        current = self.head
        while current.next:
            current = current.next
        current.next = new_node
        return f"{name} added to the end of the waitlist"
    
    def remove(self, name):
        if not self.head:
            return f"{name} not found"
        
        if self.head.name == name:
            self.head = self.head.next
            return f"Removed {name} from the waitlist"
        
        current = self.head
        while current.next and current.next.name != name:
            current = current.next
        
        if current.next:
            current.next = current.next.next
            return f"Removed {name} from the waitlist"
        return f"{name} not found"
    
    def print_list(self):
        if not self.head:
            print("The waitlist is empty")
            return
        
        print("Current waitlist:")
        current = self.head
        while current:
            print(f"- {current.name}")
            current = current.next

def waitlist_generator():
    waitlist = LinkedList()
    
    while True:
        print("\n--- Waitlist Manager ---")
        print("1. Add customer to front")
        print("2. Add customer to end")
        print("3. Remove customer by name")
        print("4. Print waitlist")
        print("5. Exit")
        
        choice = input("Choose an option (1–5): ")
        
        if choice == "1":
            name = input("Enter customer name to add to front: ")
            print(waitlist.add_front(name))
        elif choice == "2":
            name = input("Enter customer name to add to end: ")
            print(waitlist.add_end(name))
        elif choice == "3":
            name = input("Enter customer name to remove: ")
            print(waitlist.remove(name))
        elif choice == "4":
            waitlist.print_list()
        elif choice == "5":
            print("Exiting waitlist manager.")
            break
        else:
            print("Invalid option. Please choose 1–5.")

if __name__ == "__main__":
    waitlist_generator()

'''
The code is for a waitlist manager that is able to control how its waitlist behaves. The core functions are add, remove, and modify names. The code starts with a  'Node' class 
that is able to store each customer's name and has a pointer that will point to the next node. The 'LinkedList' class controls the waitlist with a `head` attribute. The 'add_front' 
function adds a name to the start of the list, and the 'add_end' function places a name at the end of the list. There is a method that checks if a name has already been entered 
into the list. If there is, the name will not be added to the list. The 'remove' method removes a name from the list. The 'print_list' displays the names entered.

The 'head' is important as it is the one controlling all the operations. It allows nodes to add, remove, or modify names. Without it, the list would be inaccessible, as 
there is no other reference to the nodes.

Engineers might need this manager in settings like restaurant waitlists or concert sections. The duplication checker prevents stuff like double-booking. Managers like 
these are perfect for when there is much adding and removing data, as it involves a lot of memory movement. 
'''
