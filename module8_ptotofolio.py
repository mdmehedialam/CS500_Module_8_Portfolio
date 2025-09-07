# Md Mehedi Alam
# CS500
# Module 8: Portfolio Project
# Portfolio Project: From Milestone 1 & 2 with additional tasks



class ItemToPurchase:
    def __init__(self, item_name="none", item_price=0.0, item_quantity=0, item_description=""):
        """
        Default constructor for ItemToPurchase class
        Initializes item's name = "none", item's price = 0, item's quantity = 0
        """
        self.item_name = item_name
        self.item_price = item_price
        self.item_quantity = item_quantity
        self.item_description = item_description
    
    def print_item_cost(self):
        """
        Prints the item cost in the format: item_name quantity @ $price = $total
        """
        total_cost = self.item_price * self.item_quantity
        print(f"{self.item_name} {self.item_quantity} @ ${self.item_price:.0f} = ${total_cost:.0f}")
    
    def print_item_description(self):
        """
        Prints the item description in the format: item_name: description
        """
        print(f"{self.item_name}: {self.item_description}")


class ShoppingCart:
    def __init__(self, customer_name="none", current_date="January 1, 2020"):
        """
        Parameterized constructor for ShoppingCart class
        """
        self.customer_name = customer_name
        self.current_date = current_date
        self.cart_items = []
    
    def add_item(self, item):
        """
        Adds an item to cart_items list
        """
        self.cart_items.append(item)
    
    def remove_item(self, item_name):
        """
        Removes item from cart_items list by name
        """
        item_found = False
        for item in self.cart_items:
            if item.item_name == item_name:
                self.cart_items.remove(item)
                item_found = True
                break
        
        if not item_found:
            print("Item not found in cart. Nothing removed.")
    
    def modify_item(self, item):
        """
        Modifies an item's description, price, and/or quantity
        """
        item_found = False
        for cart_item in self.cart_items:
            if cart_item.item_name == item.item_name:
                # Only modify if the new values are not default values
                if item.item_description != "":
                    cart_item.item_description = item.item_description
                if item.item_price != 0:
                    cart_item.item_price = item.item_price
                if item.item_quantity != 0:
                    cart_item.item_quantity = item.item_quantity
                item_found = True
                break
        
        if not item_found:
            print("Item not found in cart. Nothing modified.")
    
    def get_num_items_in_cart(self):
        """
        Returns quantity of all items in cart
        """
        total_quantity = 0
        for item in self.cart_items:
            total_quantity += item.item_quantity
        return total_quantity
    
    def get_cost_of_cart(self):
        """
        Determines and returns the total cost of items in cart
        """
        total_cost = 0
        for item in self.cart_items:
            total_cost += item.item_price * item.item_quantity
        return total_cost
    
    def print_total(self):
        """
        Outputs total of objects in cart
        """
        print(f"{self.customer_name}'s Shopping Cart - {self.current_date}")
        print(f"Number of Items: {self.get_num_items_in_cart()}")
        
        if len(self.cart_items) == 0:
            print("SHOPPING CART IS EMPTY")
        else:
            for item in self.cart_items:
                item.print_item_cost()
            print(f"Total: ${self.get_cost_of_cart():.0f}")
    
    def print_descriptions(self):
        """
        Outputs each item's description
        """
        print(f"{self.customer_name}'s Shopping Cart - {self.current_date}")
        print("Item Descriptions")
        
        if len(self.cart_items) == 0:
            print("SHOPPING CART IS EMPTY")
        else:
            for item in self.cart_items:
                item.print_item_description()


def print_menu(cart):
    """
    Prints the menu of options to manipulate the shopping cart
    """
    print("\nMENU")
    print("a - Add item to cart")
    print("r - Remove item from cart")
    print("c - Change item quantity")
    print("i - Output items' descriptions")
    print("o - Output shopping cart")
    print("q - Quit")


def main():
    """
    Main function that runs the shopping cart program
    """
    # Step 7: Prompt user for customer's name and today's date
    print("Enter customer's name:")
    customer_name = input()
    print("Enter today's date:")
    current_date = input()
    
    print(f"Customer name: {customer_name}")
    print(f"Today's date: {current_date}")
    
    # Create ShoppingCart object
    cart = ShoppingCart(customer_name, current_date)
    
    # Menu loop
    while True:
        print_menu(cart)
        print("Choose an option:")
        choice = input().strip().lower()
        
        if choice == 'q':
            print("Goodbye!")
            break
        elif choice == 'a':
            # Step 8: Add item to cart
            print("\nADD ITEM TO CART")
            print("Enter the item name:")
            item_name = input()
            print("Enter the item description:")
            item_description = input()
            print("Enter the item price:")
            item_price = float(input())
            print("Enter the item quantity:")
            item_quantity = int(input())
            
            new_item = ItemToPurchase(item_name, item_price, item_quantity, item_description)
            cart.add_item(new_item)
            
        elif choice == 'r':
            # Step 9: Remove item from cart
            print("\nREMOVE ITEM FROM CART")
            print("Enter name of item to remove:")
            item_name = input()
            cart.remove_item(item_name)
            
        elif choice == 'c':
            # Step 10: Change item quantity
            print("\nCHANGE ITEM QUANTITY")
            print("Enter the item name:")
            item_name = input()
            print("Enter the new quantity:")
            new_quantity = int(input())
            
            # Create new ItemToPurchase object with only the name and new quantity
            modified_item = ItemToPurchase(item_name, 0, new_quantity, "")
            cart.modify_item(modified_item)
            
        elif choice == 'i':
            # Step 6: Output items' descriptions
            print("\nOUTPUT ITEMS' DESCRIPTIONS")
            cart.print_descriptions()
            
        elif choice == 'o':
            # Step 6: Output shopping cart
            print("\nOUTPUT SHOPPING CART")
            cart.print_total()
            
        else:
            print("Invalid choice. Please try again.")


# Example usage for Milestone 1 (Steps 1-3)
def milestone_1_example():
    """
    Example implementation for Milestone 1 (Steps 1-3)
    """
    print("=== MILESTONE 1 EXAMPLE ===")
    
    # Step 2: Create two ItemToPurchase objects
    print("Item 1")
    print("Enter the item name:")
    item1_name = input()
    print("Enter the item price:")
    item1_price = float(input())
    print("Enter the item quantity:")
    item1_quantity = int(input())
    
    print("\nItem 2")
    print("Enter the item name:")
    item2_name = input()
    print("Enter the item price:")
    item2_price = float(input())
    print("Enter the item quantity:")
    item2_quantity = int(input())
    
    # Create ItemToPurchase objects
    item1 = ItemToPurchase(item1_name, item1_price, item1_quantity)
    item2 = ItemToPurchase(item2_name, item2_price, item2_quantity)
    
    # Step 3: Add costs and output total
    print("\nTOTAL COST")
    item1.print_item_cost()
    item2.print_item_cost()
    
    total_cost = item1.item_price * item1.item_quantity + item2.item_price * item2.item_quantity
    print(f"Total: ${total_cost:.0f}")


if __name__ == "__main__":
    # Uncomment the line below to run Milestone 1 example If required

    # milestone_1_example()
    
    # Run the main shopping cart program
    main()
