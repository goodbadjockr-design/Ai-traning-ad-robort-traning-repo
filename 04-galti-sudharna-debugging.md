# 04 — Galti Sudharna / Debugging (Hinglish)

Galti (bug) har coder se hoti hai. Fark sirf itna hai:
achha coder error padhkar sudharta hai, ghabrata nahi.

## Error padhna seekho
Error message me 3 cheez hoti hai:
1. **File ka naam** — galti kahan hai.
2. **Line number** — kis line par hai.
3. **Error ka naam** — galti kya hai.

Example:
```
NameError: name 'umar' is not defined
```
Matlab: `umar` naam ka variable banaya hi nahi, ya spelling galat hai.

## Aam galtiyan
| Error | Matlab | Sudhaar |
|---|---|---|
| SyntaxError | Likhne ka tarika galat (bracket, colon bhool gaye) | Us line ko dhyaan se dekho |
| NameError | Naam nahi mila | Spelling check karo, pehle variable banao |
| TypeError | Galat type jod diya, jaise number + text | Dono ko ek type karo |
| IndexError | List me utni cheez hi nahi | List ki lambai check karo |
| IndentationError | Line andar-bahar galat (Python) | Space barabar rakho |

## Debugging ka tarika — step by step
1. Error ka **aakhri line** pehle padho — wahi asli wajah hai.
2. Line number par jao, wo line aur uske upar wali line dekho.
3. Samajh na aaye to beech me `print()` lagao —
   dekho value kya aa rahi hai.
4. Ek baar me **ek hi cheez** badlo, phir chalao.
5. Chhota example banao: sirf galti wala hissa alag chalao.
6. Sudhar jaye to note karo: galti kya thi, agli baar yaad rahega.

## Example — print se galti pakadna
```python
daam = 100
chhoot = 20
print("daam:", daam, "chhoot:", chhoot)  # value check
kul = daam - chhoot
print(kul)  # 80
```

## Niyam
- Error chhupao mat, padho.
- Ek saath 10 cheez mat badlo.
- Kaam karta code pehle save karo, phir badlo.
- Samajh na aaye to error ka naam search karo — sabke saath hota hai.
