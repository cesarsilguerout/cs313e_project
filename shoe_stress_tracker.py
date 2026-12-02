"""
Cesar Silguero
CS 313E Project
11/11/26
"""

import csv

class Shoe:
    """
    Stores individual shoe data and processes it to get
    distance and mechanical stress values.
    """

    def __init__(self, model_name):
        self.model_name = model_name
        self.mileage = 0.0
        self.stress = 0.0

    def add_run(self, distance, pace):
        """
        Determines mechanical stress and added mileage
        Stress is determined by a factor of 10/pace so the larger the pace,
        the less stress added.
        Stress is determined directly by the distance.
        """

        stress_factor = 10 / pace
        self.stress += (stress_factor * distance)
        self.mileage += distance

    def __str__(self):
        return (
            f"Shoe: {self.model_name: <18} | "
            f"Total Mileage: {self.mileage: >5.2f} | "
            f"Stress: {self.stress: >6.2f}"
        )

class Fatigue:
    """
    Process the run data from the csv file and creates Shoe objects for each shoe.
    It loops through the different run entries and adds everything to the object.
    """

    def __init__(self):
        self.inventory = {}

    def load_runs(self, filename):
        """
        Receives run data and sends it to the class to process
        """

        with open(filename, mode = 'r', encoding = "utf-8") as file:
            reader = csv.DictReader(file)
            for row in reader:
                name = row['Model']
                distance = float(row['Distance'])
                pace = float(row['Pace'])

                if name not in self.inventory:
                    self.inventory[name] = Shoe(name)

                self.inventory[name].add_run(distance, pace)

    def log_run(self, name, distance, pace):
        """
        Add a run that is not already in the csv file
        """
        if name not in self.inventory:
            self.inventory[name] = Shoe(name)

        self.inventory[name].add_run(distance, pace)
    
    def sort_stress(self):
        """
        Sorts the shoes by stress levels
        """

        shoes = list(self.inventory.values())
        n = len(shoes)

        for i in range(n):
            swapped = False

            for j in range(0, n - i - 1):
                
                if shoes[j].stress < shoes[j + 1].stress:
                    shoes[j], shoes[j + 1] = shoes[j + 1], shoes[j]
                    swapped = True

            if not swapped:
                break

        return shoes

def run_menu(tracker):
    while True:
        print("\nSHOE REPLACEMENT TRACKER")
        print("1. View shoe inventory (sorted by stress)")
        print("2. Log a new run")
        print("3. Look up a specific shoe")
        print("4. Exit")

        choice = input("Select an option (1-4): ")

        if choice == "1":
            print("\nSHOE INVENTORY (HIGHEST STRESS FIRST)")
            for shoe in tracker.sort_stress():
                print(shoe)

        elif choice == "2":
            model = input("Enter shoe model: ").strip()
            if not model:
                print("Shoe model cannot be empty.")
                continue

            try:
                distance = float(input("Enter distance (miles): "))
                pace = float(input("Enter pace (decimal min/mile, e.g. 8.5): "))
                if distance <= 0 or pace <= 0:
                    print("Distance and pace must be positive numbers.")
                    continue

            except ValueError:
                print("Invalid number. Please try again.")
                continue

            tracker.log_run(model, distance, pace)
            print(f"Logged {distance:.2f} mi @ {pace:.2f} pace for {model}.")

        elif choice == "3":
            model = input("Enter exact shoe model to look up: ").strip()
            if model in tracker.inventory:
                print(tracker.inventory[model])
            else:
                print(f"{model} not found in inventory")

        elif choice == "4":
            print("Exiting Shoe Replacement Tracker.")
            break

        else:
            print("Invalid choice. Please enter a number from 1 to 4")


if __name__ == "__main__":
    fatigue_tracker = Fatigue()

    fatigue_tracker.load_runs("running_log.csv")

    run_menu(fatigue_tracker)
