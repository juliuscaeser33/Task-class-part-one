# Implement a class Car.     
# Class fields should store the following:
#     model,
#     year of release,
#     manufacturer,
#     engine capacity, 
#     color, 
#     price.
# Implement class methods for data input and output, 
# provide access to individual fields through class methods.

class Car:    
    def __init__(self, model, year, manufacturer, engine_capacity, color, price):
        self.model = model
        self.year = year
        self.manufacturer = manufacturer
        self.engine_capacity = engine_capacity
        self.color = color
        self.price = price
    def input_data(self):
        self.model = input("Enter the model of the car: ")
        self.year = input("Enter the year of release: ")
        self.manufacturer = input("Enter the manufacturer of the car: ")
        self.engine_capacity = input("Enter the engine capacity of the car: ")
        self.color = input("Enter the color of the car: ")
        self.price = float(input("Enter the price of the car: "))



    def display_data(self):
        print(f"Model: {self.model}")
        print(f"Year: {self.year}")
        print(f"Manufacturer: {self.manufacturer}")
        print(f"Engine Capacity: {self.engine_capacity}L")
        print(f"Color: {self.color}")
        print(f"Price: PLN{self.price}")
    

    def set_model(self, model):
        self.model = model

    def get_model(self):
        return self.model
    
    def set_year(self, year):
        self.year = year

    def get_year(self):
        return self.year
    
    def set_manufacturer(self, manufacturer):
        self.manufacturer = manufacturer

    def get_manufacturer(self):
        return self.manufacturer
    
    def set_engine_capacity(self, engine_capacity):
    
        self.engine_capacity = engine_capacity

    def get_engine_capacity(self):
        return self.engine_capacity
    
    def set_color(self, color):
        self.color = color

    def get_color(self):
        return self.color
    
    def set_price(self, price):
        self.price = price

    def get_price(self):
        return self.price

if __name__ == "__main__":
    Mycar = Car("","","","","","")
    Mycar.input_data()
    print("\nCar Details:")
    Mycar.display_data()
   
  
