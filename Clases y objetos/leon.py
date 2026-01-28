from animal import Animal

class Leon(Animal):

    def __init__(self, race: str, type: str, num_patas: int) -> None:
        super().__init__(race, type)
        self.__num_patas = num_patas

    def move(self) -> None:
        print(f"[Leon] El {self.get_race()} {self.get_type()} con {self.__num_patas} patas camina en tierra.")