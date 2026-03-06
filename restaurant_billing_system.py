#!/usr/bin/env python3
"""
Restaurant Billing System
A comprehensive Python program to calculate restaurant bills with tax, discounts, and formatted receipts.

Features:
- Menu display with items and prices
- Multiple item ordering with quantities
- Subtotal, tax, and total calculations
- Input validation
- Formatted bill display
- Optional discount calculation
- Save bill to file
- Date and time on receipt
"""

import datetime
import os
from typing import Dict, List, Tuple


class RestaurantBillingSystem:
    """Restaurant billing system class to manage orders and calculations."""
    
    def __init__(self):
        """Initialize the billing system with menu and settings."""
        # Restaurant menu with items and prices
        self.menu = {
            'Pizza': 12.99,
            'Burger': 8.99,
            'Pasta': 10.50,
            'Salad': 7.99,
            'Coffee': 3.50,
            'Tea': 2.99,
            'Soda': 2.50,
            'Water': 1.99
        }
        
        # Tax rate (GST) - can be modified as needed
        self.tax_rate = 0.05  # 5%
        
        # Current order
        self.current_order = []  # List of (item, quantity, price_per_item, total_price)
        self.subtotal = 0.0
        self.tax_amount = 0.0
        self.discount_amount = 0.0
        self.total_amount = 0.0
        
    def display_menu(self) -> None:
        """Display the restaurant menu with prices."""
        print("\n" + "="*50)
        print("           WELCOME TO TASTY BITES")
        print("="*50)
        print("              MENU ITEMS")
        print("-"*50)
        
        # Display menu items with numbers for easier selection
        for i, (item, price) in enumerate(self.menu.items(), 1):
            print(f"{i:2d}. {item:<15} - ${price:>6.2f}")
        
        print("-"*50)
        print(f"Tax Rate: {self.tax_rate*100}%")
        print("="*50)
    
    def get_item_by_number(self, number: int) -> Tuple[str, float]:
        """
        Get item name and price by menu number.
        
        Args:
            number: Menu item number (1-based)
            
        Returns:
            Tuple of (item_name, price) or (None, 0) if invalid
        """
        try:
            item_list = list(self.menu.items())
            if 1 <= number <= len(item_list):
                return item_list[number - 1]
            else:
                return None, 0
        except:
            return None, 0
    
    def get_valid_quantity(self) -> int:
        """Get valid quantity input from user with validation."""
        while True:
            try:
                quantity = int(input("Enter quantity: "))
                if quantity > 0:
                    return quantity
                else:
                    print("Quantity must be greater than 0. Please try again.")
            except ValueError:
                print("Invalid input. Please enter a valid number.")
    
    def get_valid_yes_no(self, prompt: str) -> bool:
        """Get yes/no input from user with validation."""
        while True:
            response = input(prompt).strip().lower()
            if response in ['y', 'yes', '1', 'true']:
                return True
            elif response in ['n', 'no', '0', 'false']:
                return False
            else:
                print("Please enter 'y' for yes or 'n' for no.")
    
    def add_item_to_order(self) -> None:
        """Add an item to the current order."""
        try:
            item_number = int(input("\nEnter menu item number: "))
            item_name, price = self.get_item_by_number(item_number)
            
            if item_name:
                print(f"Selected: {item_name} - ${price:.2f}")
                quantity = self.get_valid_quantity()
                
                total_price = price * quantity
                self.current_order.append((item_name, quantity, price, total_price))
                
                print(f"Added to order: {item_name} x{quantity} = ${total_price:.2f}")
            else:
                print("Invalid menu item number. Please try again.")
                
        except ValueError:
            print("Invalid input. Please enter a valid number.")
    
    def calculate_bill(self) -> None:
        """Calculate subtotal, tax, discount, and total amounts."""
        # Calculate subtotal
        self.subtotal = sum(item[3] for item in self.current_order)
        
        # Calculate tax
        self.tax_amount = self.subtotal * self.tax_rate
        
        # Check for discount
        apply_discount = self.get_valid_yes_no("\nDo you have a discount? (y/n): ")
        if apply_discount:
            discount_percent = self.get_valid_discount()
            self.discount_amount = self.subtotal * (discount_percent / 100)
        else:
            self.discount_amount = 0
        
        # Calculate final total
        self.total_amount = self.subtotal + self.tax_amount - self.discount_amount
    
    def get_valid_discount(self) -> float:
        """Get valid discount percentage from user."""
        while True:
            try:
                discount = float(input("Enter discount percentage (0-100): "))
                if 0 <= discount <= 100:
                    return discount
                else:
                    print("Discount must be between 0 and 100.")
            except ValueError:
                print("Invalid input. Please enter a valid number.")
    
    def print_receipt(self) -> None:
        """Print a formatted receipt."""
        # Get current date and time
        current_time = datetime.datetime.now()
        date_str = current_time.strftime("%Y-%m-%d")
        time_str = current_time.strftime("%H:%M:%S")
        
        print("\n" + "="*60)
        print("                    TASTY BITES RESTAURANT")
        print("="*60)
        print(f"Date: {date_str}                    Time: {time_str}")
        print(f"Order ID: TB{current_time.strftime('%Y%m%d%H%M%S')}")
        print("-"*60)
        print(f"{'Item':<20} {'Qty':<5} {'Price':<8} {'Total':<10}")
        print("-"*60)
        
        # Print each item
        for item_name, quantity, price_per_item, total_price in self.current_order:
            print(f"{item_name:<20} {quantity:<5} ${price_per_item:<7.2f} ${total_price:<9.2f}")
        
        print("-"*60)
        print(f"{'Subtotal:':<40} ${self.subtotal:>9.2f}")
        print(f"{'Tax ({self.tax_rate*100}%):':<40} ${self.tax_amount:>9.2f}")
        if self.discount_amount > 0:
            print(f"{'Discount:':<40} -${self.discount_amount:>8.2f}")
        print("="*60)
        print(f"{'TOTAL:':<40} ${self.total_amount:>9.2f}")
        print("="*60)
        print("        Thank you for dining with us!")
        print("           Please visit again!")
        print("="*60)
    
    def save_receipt_to_file(self) -> None:
        """Save the receipt to a text file."""
        try:
            # Create receipts directory if it doesn't exist
            receipts_dir = "receipts"
            if not os.path.exists(receipts_dir):
                os.makedirs(receipts_dir)
            
            # Generate filename with timestamp
            current_time = datetime.datetime.now()
            filename = f"{receipts_dir}/receipt_{current_time.strftime('%Y%m%d_%H%M%S')}.txt"
            
            # Write receipt to file
            with open(filename, 'w') as file:
                # Write header
                file.write("="*60 + "\n")
                file.write("                    TASTY BITES RESTAURANT\n")
                file.write("="*60 + "\n")
                file.write(f"Date: {current_time.strftime('%Y-%m-%d')}                    Time: {current_time.strftime('%H:%M:%S')}\n")
                file.write(f"Order ID: TB{current_time.strftime('%Y%m%d%H%M%S')}\n")
                file.write("-"*60 + "\n")
                file.write(f"{'Item':<20} {'Qty':<5} {'Price':<8} {'Total':<10}\n")
                file.write("-"*60 + "\n")
                
                # Write items
                for item_name, quantity, price_per_item, total_price in self.current_order:
                    file.write(f"{item_name:<20} {quantity:<5} ${price_per_item:<7.2f} ${total_price:<9.2f}\n")
                
                file.write("-"*60 + "\n")
                file.write(f"{'Subtotal:':<40} ${self.subtotal:>9.2f}\n")
                file.write(f"{'Tax ({self.tax_rate*100}%):':<40} ${self.tax_amount:>9.2f}\n")
                if self.discount_amount > 0:
                    file.write(f"{'Discount:':<40} -${self.discount_amount:>8.2f}\n")
                file.write("="*60 + "\n")
                file.write(f"{'TOTAL:':<40} ${self.total_amount:>9.2f}\n")
                file.write("="*60 + "\n")
                file.write("        Thank you for dining with us!\n")
                file.write("           Please visit again!\n")
                file.write("="*60 + "\n")
            
            print(f"\nReceipt saved to: {filename}")
            
        except Exception as e:
            print(f"Error saving receipt: {e}")
    
    def clear_order(self) -> None:
        """Clear the current order."""
        self.current_order = []
        self.subtotal = 0.0
        self.tax_amount = 0.0
        self.discount_amount = 0.0
        self.total_amount = 0.0
    
    def run(self) -> None:
        """Main program loop."""
        print("Restaurant Billing System")
        print("=" * 30)
        
        while True:
            # Display menu
            self.display_menu()
            
            # Take orders
            while True:
                self.add_item_to_order()
                
                # Ask if user wants to add more items
                if not self.get_valid_yes_no("\nAdd another item? (y/n): "):
                    break
            
            # If order is not empty, calculate and display bill
            if self.current_order:
                self.calculate_bill()
                self.print_receipt()
                
                # Ask if user wants to save receipt
                if self.get_valid_yes_no("\nSave receipt to file? (y/n): "):
                    self.save_receipt_to_file()
            else:
                print("\nNo items in order.")
            
            # Ask if user wants to start a new order
            if not self.get_valid_yes_no("\nStart a new order? (y/n): "):
                print("\nThank you for using Restaurant Billing System!")
                print("Goodbye!")
                break
            
            # Clear current order for new customer
            self.clear_order()
            print("\n" + "="*60)
            print("NEW ORDER")
            print("="*60)


def main():
    """Main function to run the restaurant billing system."""
    # Create and run the billing system
    billing_system = RestaurantBillingSystem()
    billing_system.run()


if __name__ == "__main__":
    main()