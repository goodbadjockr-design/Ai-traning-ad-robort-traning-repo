# 01 — Coding Basics (Hinglish)

## Coding kya hai?
Computer ko step-by-step batana ki kya karna hai. Computer khud nahi sochta,
jo likha hai wahi karta hai. Isliye saaf aur sahi order me likhna padta hai.

## Har program ke 3 hisse
1. **Input** — jaankari lena (naam, umar, number)
2. **Process** — us par kaam karna (jodna, faisla lena)
3. **Output** — jawab dikhana (screen par print)

## Zaroori shabd
| Shabd | Matlab | Example |
|---|---|---|
| Variable | Value yaad rakhne wala dabba | `umar = 19` |
| Data type | Value kis type ki hai: number, text, haan/na | `19`, `"Boss"`, `true` |
| String | Text, quotes me likhte hain | `"Namaste"` |
| Integer | Pura number | `42` |
| Float | Dashamlav wala number | `3.14` |
| Boolean | Sirf true ya false | `true` |
| If / Else | Faisla: agar aisa hai to ye, warna wo | neeche dekho |
| Loop | Ek kaam baar-baar | 1 se 5 ginna |
| Function | Naam diya hua kaam, baar-baar use | `jodo(2, 3)` |
| Array / List | Bahut si value ek saath | `[1, 2, 3]` |
| Comment | Code me note, computer use nahi padhta | `# ye note hai` |

## If / Else — faisla lena
```python
umar = 19
if umar >= 18:
    print("Vote de sakte ho")
else:
    print("Abhi nahi")
```

## Loop — baar-baar kaam
```python
for i in range(1, 6):
    print(i)   # 1, 2, 3, 4, 5
```

## Function — kaam ko naam do
```python
def jodo(a, b):
    return a + b

print(jodo(20, 10))   # 30
```

## Achhe code ke niyam
- Naam saaf rakho: `umar`, `kul_daam` — `x`, `y` mat rakho.
- Ek function ek hi kaam kare.
- Code chhota rakho, pehle chalao phir bada karo.
- Galti aaye to ghabrao mat, error padho (file 04 dekho).
- Password, OTP, API key code me kabhi mat likho.
