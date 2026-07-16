class Character:
    def __init__(self, name: str, max_hp: int):
        if max_hp <= 0:
            raise ValueError("max_hp must be positive")
        self.name = name
        self._max_hp = max_hp
        self.__hp = max_hp

    @property
    def hp(self) -> int:
        return self.__hp

    @property
    def max_hp(self) -> int:
        return self._max_hp

    def take_damage(self, amount: int) -> None:
        if amount < 0:
            raise ValueError("damage amount must not be negative")
        self.__hp = max(self.__hp - amount, 0)

    def heal(self, amount: int) -> None:
        if amount < 0:
            raise ValueError("heal amount must not be negative")
        self.__hp = min(self.__hp + amount, self._max_hp)

    def is_alive(self) -> bool:
        return self.__hp > 0
