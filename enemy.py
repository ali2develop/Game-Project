import random
class Enemy():

    def __init__(self,name='enemy',hit_points=0,lives=1):
        self.name = name
        self.hit_points = hit_points
        self.lives = True


    def _take_damage(self, damage):
        remaining_points = self.hit_points - damage
        if remaining_points >= 0:
            self.hit_points = remaining_points
            print(f'I took damage {damage} Now my live is {remaining_points}')
        else:
            self.lives -= 1
            if self.lives > 0:
                print(f'{self.name} Life lost')
            else:
                print(f'Arrrrggghhh {self.name}I Died !')
                self.lives = False

    def __str__(self):
        return f'Enemy Name = {self.name}, Lives = {self.lives}, Hit points = {self.hit_points}'


class Bloodmoon(Enemy):
    def __init__(self,name):
        super().__init__(name=name,lives=1,hit_points=20)

    def _blood_drink(self):
        return f'I will drink your blood My name is {self.name}'

class Sakura(Enemy):
    def __init__(self,name):
        super().__init__(name=name,lives=3,hit_points=30)

    def ducked(self):
        if random.randint(1,5) == 5:
            print(f"******************** HAHAHA I AM DUCKED ********************")
            return True
        else:
            return False

class KingBloodMonster(Bloodmoon):
    def __init__(self,name):
        super().__init__(name)
        self.hit_points = 150

    def _take_damage(self, damage):
        super()._take_damage(damage//4)





















