## 🎰 PyCasino - Библиотека казино-игр на Python

В каждой игре все сгенерированные данные хэшируются для обеспечения полной честности и безопасности игры!

---

### 🎲 Доступные игры

1. **Блэкджек** (`Blackjack`)
2. **Слоты** (`Slot`) 
3. **Нвути** (`Nvuti`)

---

### ⚡ Быстрый старт (`Nvuti`)

```python
from pycasino import Nvuti, NvutiTypeNumberEnum
from pycasino.hash import HashSHA1Generator


nvuti = Nvuti.create_game(
    percent_win=10,
    type_number=NvutiTypeNumberEnum.LOW,
    hash_generator=HashSHA1Generator
)

result = nvuti.start_game(bet=100)
print(result)
```