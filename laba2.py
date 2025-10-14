import random

class Human:
    def __init__(self, name, health):
        self.name = name
        self.health = health
        self.max_health = health

    def is_alive(self):
        return self.health > 0

    def take_damage(self, dmg):
        self.health = max(0, self.health - dmg)


class CaptainAmerica(Human):
    def __init__(self):
        super().__init__("Капитан Америка", 120)
        self.dmg = 25

    def attack(self, boss):
        if self.is_alive() and boss.is_alive():
            boss.take_damage(self.dmg)
            print(f"{self.name} атакует. У Таноса осталось {boss.health} HP.")


class DoctorStrange(Human):
    def __init__(self):
        super().__init__("Доктор Стрэндж", 80)

    def heal(self, hero):
        if self.is_alive() and hero.is_alive():
            heal = min(20, hero.max_health - hero.health)
            hero.health += heal
            print(f"{self.name} лечит {hero.name}. Теперь у него {hero.health} HP.")


class SpiderMan(Human):
    def __init__(self):
        super().__init__("Человек-паук", 100)
        self.dmg = 20

    def attack(self, boss):
        if self.is_alive() and boss.is_alive():
            boss.take_damage(self.dmg)
            print(f"{self.name} атакует. У Таноса осталось {boss.health} HP.")


class Thanos:
    def __init__(self):
        self.name = "Танос"
        self.health = 200
        self.dmg = 30

    def is_alive(self):
        return self.health > 0

    def take_damage(self, dmg):
        self.health = max(0, self.health - dmg)

    def attack(self, heroes):
        for h in heroes:
            if h.is_alive():
                h.take_damage(self.dmg)
                print(f"Танос атакует {h.name}. У него осталось {h.health} HP.")
                break


def play():
    # Создание персонажей
    cap = CaptainAmerica()
    strange = DoctorStrange()
    spider = SpiderMan()
    thanos = Thanos()

    heroes = [cap, strange, spider]

    while thanos.is_alive() and any(h.is_alive() for h in heroes):
        print(f"\nТанос: {thanos.health} HP")
        print(f"Капитан: {cap.health}, Стрэндж: {strange.health}, Паук: {spider.health}")

        print("\n1. Капитан атакует")
        print("2. Стрэндж лечит Капитана")
        print("3. Паук атакует")
        act = input("Ваш выбор: ")

        if act == "1" and cap.is_alive():
            cap.attack(thanos)
        elif act == "2" and strange.is_alive() and cap.is_alive():
            strange.heal(cap)
        elif act == "3" and spider.is_alive():
            spider.attack(thanos)
        else:
            print("Недопустимое действие.")

        if thanos.is_alive():
            thanos.attack(heroes)

    print("\nИгра окончена.")
    if thanos.is_alive():
        print("Танос победил.")
    else:
        print("Герои победили!")


play()












































