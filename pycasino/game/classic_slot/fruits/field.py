from random import randint

from .fruit import Fruit


class Field:
    def __init__(self, field: list):
        self.field = field

    @classmethod
    def generate_field(cls) -> list:
        fruits = (
            Fruit(emoji='⭐️', chance=5),
            Fruit(emoji='🍌', chance=10),
            Fruit(emoji='🍇', chance=15),
            Fruit(emoji='🍊', chance=20),
            Fruit(emoji='🍋', chance=25),
            Fruit(emoji='🍒', chance=25)
        )

        total_chance = sum([fruit.chance for fruit in fruits])
        cumulative_chances = []
        current_sum = 0

        for fruit in fruits:
            current_sum += fruit.chance
            cumulative_chances.append((current_sum, fruit))

        field = []
        for _ in range(5):
            chance = randint(0, total_chance - 1)

            for cumulative_chance, fruit in cumulative_chances:
                if chance < cumulative_chance:
                    field.append(fruit)
                    break

        return field
