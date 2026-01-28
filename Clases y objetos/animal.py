class Animal:

    def __init__(self, race: str, type: str) -> None:
        self.__race = race
        self.__type = type

        print(f"-> New Animal created: {self.__race} ({self.__type})")

    def get_race(self) -> str:
        return self.__race

    def get_type(self) -> str:
        return self.__type

    def move(self) -> None:
        print("The animal moved.")