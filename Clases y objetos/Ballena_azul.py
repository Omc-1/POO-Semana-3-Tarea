from animal import Animal

class Ballena_azul(Animal):

    def __init__(self, race: str, type: str, is_runner: bool) -> None:
        super().__init__(race, type)
        self.__is_runner = is_runner

    def move(self) -> None:
        animal_type = "runner" if self.__is_runner else "enorme"
        print(f"[Ballena_azul] La {animal_type} {self.get_race()} nada en el océano.")
