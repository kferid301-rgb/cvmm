class Cat:
    def __init__(self, name):
        self.name = name
        self.satiety = 50
        self.energy = 50
        self.mood = 50

    def eat(self):
        self.satiety = min(self.satiety + 30, 100)
        print(f"{self.name} ест")

    def sleep(self):
        self.energy = min(self.energy + 40, 100)
        self.satiety -= 10
        print(f"{self.name} спит")

    def play(self):
        self.mood = min(self.mood + 30, 100)
        self.energy -= 20
        self.satiety -= 15
        print(f"{self.name} играет")

    def live_day(self):
        if self.satiety < 40:
            self.eat()
        elif self.energy < 40:
            self.sleep()
        else:
            self.play()
        self.mood -= 5
        print(f"Сытость: {self.satiety}, энергия: {self.energy}, настроение: {self.mood}")


cat = Cat("Барсик")

for day in range(1, 8):
    print(f"\nДень {day}")
    cat.live_day()