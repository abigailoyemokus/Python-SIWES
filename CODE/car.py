class Car:
    def __init__(self, make, model, year):
        self.make = make
        self.model = model
        self.year = year
        self.speed = 0
        self.engine_on = False

    def start_engine(self):
        self.engine_on = True
        print("Engine started.")

    def accelerate(self):
        if self.engine_on:
            self.speed += 20
            print("Current speed:", self.speed, "km/h")
        else:
            print("Start the engine first.")

    def brake(self):
        self.speed = max(0, self.speed - 20)
        print("Current speed:", self.speed, "km/h")

    def check_status(self):
        print("\n--- CAR STATUS ---")
        print("Make:", self.make)
        print("Model:", self.model)
        print("Year:", self.year)
        print("Speed:", self.speed, "km/h")


my_car = Car("Toyota", "Camry", 2020)

my_car.start_engine()
my_car.accelerate()
my_car.accelerate()
my_car.brake()
my_car.check_status()