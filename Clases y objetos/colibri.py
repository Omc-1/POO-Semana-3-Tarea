from animal import Animal

class Colibri(Animal):

    def __init__(self, race: str, type: str, max_altitude: float) -> None:
        super().__init__(race, type)
        self.__max_altitude = max_altitude

    def move(self) -> None:
        print(f"[Colibri] El {self.get_race()} vuela a una altitud máxima de {self.__max_altitude} metros.")
