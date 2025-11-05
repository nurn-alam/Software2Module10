import random

class Car:
    def __init__(self, name):
        self.name = name
        self.travelled_distance = 0
        self.speed = random.randint(100, 200)

    def drive(self):
        self.travelled_distance += self.speed

    def speed_change(self):
        change = random.randint(-10, 15)
        self.speed += change
        if self.speed < 0:
            self.speed = 0


class Race:
    def __init__(self, name, distance, car_list):
        self.name = name
        self.distance = distance
        self.cars = car_list

    def hour_pases(self):
        for car in self.cars:
            car.speed_change()
            car.drive()

    def print_status(self):
        print(f"{'Car':10} {'Travelled Distance (km)':>24}")
        for car in self.cars:
            print(f"{car.name:10} {car.travelled_distance:>20}")

    def race_finished(self):
        for car in self.cars:
            if car.travelled_distance >= self.distance:
                return True
        return False


# --- Main Program ---
car_list = [Car(f"Car{i}") for i in range(1, 11)]
race = Race("Racing Car", 5000, car_list)

hours = 0
while not race.race_finished():
    race.hour_pases()
    hours += 1
    if hours % 10 == 0:
        print(f"\nAfter {hours} hours:")
        race.print_status()

print("\nFinal status:")
race.print_status()
print(f"\nRace finished in {hours} hours!")
