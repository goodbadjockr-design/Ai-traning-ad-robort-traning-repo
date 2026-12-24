# 11 - Testing (Code sahi hai ya nahi, jaanchna)

Bina test ke code matlab bina brake ki cycle. Chhota badlav bhi purana kaam tod sakta hai.

## Unit test - chhote hisse ki jaanch
```python
def jodo(a, b):
    return a + b

assert jodo(2, 3) == 5
assert jodo(-1, 1) == 0
print("Sab test pass")
```

## Test ke type
1. **Unit** - ek function ki jaanch.
2. **Integration** - do hisse saath me (app + database).
3. **Manual** - khud app chalakar dekho: button, screen, galat input.

## Kya-kya test karein?
- Sahi input par sahi jawab.
- Galat/khaali input par app crash na ho.
- Kinare wale case: 0, bahut bada number, khaali naam.
- Internet band ho to kya hota hai.

## Rule
Bug mile to pehle test likho jo bug dikhaye, phir fix karo, test pass matlab bug gaya.

## Practice
1. `ghatao(a,b)` ka 3 test likho.
2. Division me 0 se bhaag wala case test karo.
