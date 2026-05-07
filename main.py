class CalorieCounter:
    def __init__(self):
        self.food_list = {}
        self.calorie_total = 0

    def add_food(self, name, calories, quantity):
        self.food_list[name] = {'calories': calories, 'quantity': quantity}
        self.calorie_total += calories * quantity

    def remove_food(self, name, quantity):
        if name in self.food_list:
            self.calorie_total -= self.food_list[name]['calories'] * quantity
            if self.food_list[name]['quantity'] <= quantity:
                del self.food_list[name]
            else:
                self.food_list[name]['quantity'] -= quantity

    def get_calorie_total(self):
        return self.calorie_total

    def get_food_list(self):
        return self.food_list

    def calculate_calories_burned(self, activity, duration):
        activities = {
            'running': 10,
            'jogging': 8,
            'swimming': 12,
            'cycling': 10,
            'walking': 5
        }
        if activity in activities:
            return activities[activity] * duration
        else:
            return 0

    def calculate_calorie_deficit(self, calorie_intake, calorie_burned):
        return calorie_intake - calorie_burned


def main():
    counter = CalorieCounter()
    while True:
        print("1. Add food")
        print("2. Remove food")
        print("3. Get calorie total")
        print("4. Get food list")
        print("5. Calculate calories burned")
        print("6. Calculate calorie deficit")
        print("7. Exit")
        choice = input("Choose an option: ")
        if choice == "1":
            name = input("Enter food name: ")
            calories = float(input("Enter calories per serving: "))
            quantity = float(input("Enter quantity: "))
            counter.add_food(name, calories, quantity)
        elif choice == "2":
            name = input("Enter food name: ")
            quantity = float(input("Enter quantity: "))
            counter.remove_food(name, quantity)
        elif choice == "3":
            print("Calorie total:", counter.get_calorie_total())
        elif choice == "4":
            print("Food list:", counter.get_food_list())
        elif choice == "5":
            activity = input("Enter activity (running, jogging, swimming, cycling, walking): ")
            duration = float(input("Enter duration in hours: "))
            print("Calories burned:", counter.calculate_calories_burned(activity, duration))
        elif choice == "6":
            calorie_intake = float(input("Enter calorie intake: "))
            calorie_burned = float(input("Enter calorie burned: "))
            print("Calorie deficit:", counter.calculate_calorie_deficit(calorie_intake, calorie_burned))
        elif choice == "7":
            break
        else:
            print("Invalid option. Please choose again.")


if __name__ == "__main__":
    main()