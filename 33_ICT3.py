# Custom Exception for Salary Restriction
class SalaryRestrictionError(Exception):
    def __init__(self, message="Salary is less than ₹1,00,000. Access Denied!"):
        super().__init__(message)


# Car Class
class Car:
    def __init__(self, brand, model, price, fuel_type, transmission, color):
        self.__brand = brand
        self.__model = model
        self.__price = price
        self.__fuel_type = fuel_type
        self.__transmission = transmission
        self.__color = color

    # Encapsulation: Getters
    def get_model(self):
        return self.__model

    def get_price(self):
        return self.__price

    def get_details(self):
        return {
            "Brand": self.__brand,
            "Model": self.__model,
            "Price": self.__price,
            "Fuel Type": self.__fuel_type,
            "Transmission": self.__transmission,
            "Color": self.__color
        }


# Showroom Class
class Showroom:
    def __init__(self):
        self.inventory = []

    def view_available_cars(self):
        if not self.inventory:
            print("\nNo cars available in the showroom.")
        else:
            print("\nAvailable Cars:")
            for idx, car in enumerate(self.inventory, start=1):
                print(f"{idx}. {car.get_model()} - ₹{car.get_price()}")

    def display_car_details(self, model_name, salary):
        try:
            if salary < 100000:
                raise SalaryRestrictionError()

            for car in self.inventory:
                if car.get_model().lower() == model_name.lower():
                    print("\nCar Details:")
                    for key, value in car.get_details().items():
                        print(f"{key}: {value}")
                    return
            print("Car not found in inventory.")
        except SalaryRestrictionError as e:
            print(f"Exception: {e}")

    def sell_car(self, model_name):
        for car in self.inventory:
            if car.get_model().lower() == model_name.lower():
                self.inventory.remove(car)
                print(f"\nCar '{model_name}' sold successfully!")
                return
        print("Car not found in inventory.")

    def buy_car(self, car):
        self.inventory.append(car)
        print(f"\nCar '{car.get_model()}' added to showroom inventory.")


# Menu-Driven Program
def main():
    showroom = Showroom()

    # Adding some cars initially
    showroom.buy_car(Car("Toyota", "Fortuner", 3500000, "Diesel", "Automatic", "White"))
    showroom.buy_car(Car("Honda", "City", 1200000, "Petrol", "Manual", "Red"))
    showroom.buy_car(Car("Hyundai", "Creta", 1500000, "Diesel", "Automatic", "Black"))

    while True:
        print("\n====== Car Showroom Management System ======")
        print("1. View Available Cars")
        print("2. Display Car Details")
        print("3. Sell a Car")
        print("4. Buy a Car")
        print("5. Exit")

        choice = input("Enter your choice: ")

        if choice == "1":
            showroom.view_available_cars()

        elif choice == "2":
            model = input("Enter model name: ")
            salary = int(input("Enter your salary: "))
            showroom.display_car_details(model, salary)

        elif choice == "3":
            model = input("Enter model name to sell: ")
            showroom.sell_car(model)

        elif choice == "4":
            brand = input("Enter brand: ")
            model = input("Enter model: ")
            price = int(input("Enter price: "))
            fuel_type = input("Enter fuel type: ")
            transmission = input("Enter transmission: ")
            color = input("Enter color: ")

            new_car = Car(brand, model, price, fuel_type, transmission, color)
            showroom.buy_car(new_car)

        elif choice == "5":
            print("Exiting... Thank you!")
            break

        else:
            print("Invalid choice! Please try again.")


if __name__ == "__main__":
    main()
