#!/usr/bin/env python3
"""
Fuel Calculator Application
Calculates the weight of fuel based on volume input (gallons or liters)
"""

class FuelCalculator:
    """A class to calculate fuel weight based on volume."""
    
    # Constants
    FUEL_DENSITY = 0.839  # kg/l
    GALLONS_TO_LITERS = 3.7854  # conversion factor
    
    def __init__(self):
        """Initialize the Fuel Calculator."""
        pass
    
    def gallons_to_liters(self, gallons):
        """
        Convert gallons to liters.
        
        Args:
            gallons (float): Volume in gallons
            
        Returns:
            float: Volume in liters
        """
        return gallons * self.GALLONS_TO_LITERS
    
    def calculate_weight_from_liters(self, liters):
        """
        Calculate fuel weight from liters.
        
        Args:
            liters (float): Volume in liters
            
        Returns:
            float: Weight in kilograms
        """
        return liters * self.FUEL_DENSITY
    
    def calculate_weight_from_gallons(self, gallons):
        """
        Calculate fuel weight from gallons.
        
        Args:
            gallons (float): Volume in gallons
            
        Returns:
            float: Weight in kilograms
        """
        liters = self.gallons_to_liters(gallons)
        return self.calculate_weight_from_liters(liters)


def main():
    """Main function to run the Fuel Calculator application."""
    calculator = FuelCalculator()
    
    print("=" * 50)
    print("Welcome to the Fuel Calculator")
    print("=" * 50)
    
    while True:
        print("\nOptions:")
        print("1. Calculate weight from gallons")
        print("2. Calculate weight from liters")
        print("3. Convert gallons to liters")
        print("4. Exit")
        
        choice = input("\nEnter your choice (1-4): ").strip()
        
        if choice == "1":
            try:
                gallons = float(input("Enter amount in gallons: "))
                if gallons < 0:
                    print("Error: Amount cannot be negative.")
                    continue
                weight = calculator.calculate_weight_from_gallons(gallons)
                print(f"\n{gallons} gallons = {weight:.2f} kg")
            except ValueError:
                print("Error: Please enter a valid number.")
        
        elif choice == "2":
            try:
                liters = float(input("Enter amount in liters: "))
                if liters < 0:
                    print("Error: Amount cannot be negative.")
                    continue
                weight = calculator.calculate_weight_from_liters(liters)
                print(f"\n{liters} liters = {weight:.2f} kg")
            except ValueError:
                print("Error: Please enter a valid number.")
        
        elif choice == "3":
            try:
                gallons = float(input("Enter amount in gallons: "))
                if gallons < 0:
                    print("Error: Amount cannot be negative.")
                    continue
                liters = calculator.gallons_to_liters(gallons)
                print(f"\n{gallons} gallons = {liters:.4f} liters")
            except ValueError:
                print("Error: Please enter a valid number.")
        
        elif choice == "4":
            print("\nThank you for using Fuel Calculator. Goodbye!")
            break
        
        else:
            print("Error: Invalid choice. Please select 1-4.")


if __name__ == "__main__":
    main()
