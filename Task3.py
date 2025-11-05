from task02 import building


class Elevator:
    def __init__(self, bottom_floor, top_floor,):
        self.bottom_floor = bottom_floor
        self.top_floor = top_floor
        self.current_floor = 0

    def floor_up(self):
        if self.current_floor < self.top_floor:
            self.current_floor += 1
            print(f"Elevator is now at {self.current_floor}")

    def floor_down(self):
        if  self.current_floor > self.bottom_floor:
            self.current_floor -= 1
            if self.current_floor == self.bottom_floor:
                print(f"Elevator is now at bottom floor.")
            else:
                print(f"Elevator is now at {self.current_floor}")

    def go_to_floor(self, target_floor):
        while target_floor > self.current_floor:
            self.floor_up()
        while target_floor < self.current_floor:
            self.floor_down()

class Building:

    elevators = []

    def __init__(self, bottom_floor, top_floor, elevators):
        self.bottom_floor = bottom_floor
        self.top_floor = top_floor
        for i in range(elevators):
            self.elevators.append(Elevator(bottom_floor, top_floor))

    def run_elevator(self, elevator_num, floor_destination):
        elevator = self.elevators[elevator_num]
        print(f"\nElevator number {elevator_num + 1} is moving to {floor_destination}:")
        elevator.go_to_floor(floor_destination)


    def fire_alarm(self,):
        print("Fire!!!! all elevators to the bottum floor.")
        i = 1
        for elevator in self.elevators:
            print(f"Elevator {i}:")
            elevator.go_floor_up(elevator.bottom_floor)
            i += 1

Building = Building(0, 5, 2)
Building.run_elevator(0, 3)
Building.run_elevator(1, 4)
print()
Building.fire_alarm()