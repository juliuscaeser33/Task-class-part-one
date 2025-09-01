# Implement a class Stadium. 
# Class fields should store the following:
#     stadium's name,
#     date of opening,
#     country,
#     city, 
#     seating capacity
# Implement class methods for data input and output,
# provide access to individual fields through class methods.

class Stadium:    
    def __init__(self, name, opening_date, country, city, capacity):
        self.name = name
        self.opening_date = opening_date
        self.country = country
        self.city = city
        self.capacity = capacity

    def set_name(self, name):
        self.name = name

    def get_name(self):
        return self.name

    def set_opening_date(self, opening_date):
        self.opening_date = opening_date

    def get_opening_date(self):
        return self.opening_date

    def set_country(self, country):
        self.country = country

    def get_country(self):
        return self.country

    def set_city(self, city):
        self.city = city

    def get_city(self):
        return self.city

    def set_capacity(self, capacity):
        self.capacity = capacity

    def get_capacity(self):
        return self.capacity

    def input_stadium_info(self):
        self.name = input("Enter stadium name: ")
        self.opening_date = input("Enter opening date (YYYY-MM-DD): ")
        self.country = input("Enter country: ")
        self.city = input("Enter city: ")
        self.capacity = int(input("Enter seating capacity: "))

    def display_stadium_info(self):
        print(f"Stadium Name: {self.name}")
        print(f"Opening Date: {self.opening_date}")
        print(f"Country: {self.country}")
        print(f"City: {self.city}")
        print(f"Seating Capacity: {self.capacity}")

if __name__ == "__main__":
    stadium = Stadium("", "", "", "", "")
    stadium.input_stadium_info()
    print("\n...stadium information....")
    stadium.display_stadium_info() 
