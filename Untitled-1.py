class Vehicle:
    def __init__(self, brand, speed, engine_number):
        self.brand = brand 
        self._speed = 0 
        self.__engine_number = engine_number 

    def accelerate(self, amount):
        self._speed += amount 
        if self._speed < 0 :
            self._speed = 0 

    def brake(self, amount):
        self._speed -= abs(amount)
        


    def get_speed(self):
        return self._speed 

    def get_engine_number(self):
        return self.__engine_number 

    def vehicle_info(self):
        print(f"Brand: {self.brand}, Speed: {self._speed}") 
        


class Car(Vehicle):
    def __init__(self, brand, speed, engine_number):
        super().__init__(brand, speed, engine_number) 
        self._fuel_level = 100 

    def accelerate(self, amount):
        if self._fuel_level >= 5: 
            super().accelerate(amount) 
            self._fuel_level -= 5 
        else:
            print('No fuel!') 

    def refuel(self):
        self._fuel_level = 100
        print("Fuel refilled!")

    def vehicle_info(self):
        super().vehicle_info() 
        print(f"Fuel Level: {self._fuel_level}") 


class ElectricCar(Vehicle):
    def __init__(self, brand, speed, engine_number):
        super().__init__(brand, speed, engine_number) 
        self.__battery_level = 100

    def accelerate(self, amount):
        if self.__battery_level >= 10: 
            super().accelerate(amount) 
            self.__battery_level -= 10 
        else:
            print('Battery empty!')

    def charge(self):
        self.__battery_level = 100 
        print("Battery charged!")

    def get_battery_level(self):
        return self.__battery_level 

    def vehicle_info(self):
        super().vehicle_info() 
        print(f"Battery Level: {self.__battery_level}") 


if __name__ == "__main__":
    my_car = Car("Toyota", 0, "XYZ123")
    my_car.accelerate(30)
    my_car.get_speed()
    my_car.brake(-40)
    print(f"speed { my_car.get_speed()}")
    
   

    

