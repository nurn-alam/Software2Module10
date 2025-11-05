class Elevator:
    def __init__(self, bottom_floor, top_floor):
        self.bottom_floor = bottom_floor
        self.Top_floor = top_floor
        self.current_floor = bottom_floor

    def floor_up(self):
        if self.current_floor < self.bottom_floor:
            self.current_floor += 1
            print(f"Elevator is now at {self.current_floor}")
        else :
            print(f"Already at top floor")

    def floor_down(self):
        if  self.current_floor > self.Top_floor:
            self.current_floor -= 1
            print(f"Elevator is now at {self.current_floor}")
        else:
            print(f"already at bottom floor")

    def go_to_floor(self, target_floor):
        while target_floor > self.current_floor:
            self.floor_up()
        while target_floor < self.current_floor:
            self.floor_down()

elevator = Elevator(0, 5)
elevator.go_to_floor(5)
elevator.go_to_floor(0)