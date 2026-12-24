# Security ke liye kaun si language seekhein

> **Pehla niyam:** Security seekhna matlab apne system ko surakshit rakhna.
> Kisi dusre ke app, website ya account par bina likhi permission ke test
> karna jurm hai. Practice sirf apne device, apni website, ya
> TryHackMe / HackTheBox / PortSwigger jaise lab par karo.

Security ek hi language se nahi aati. Neeche wali list wahi hai jo
asli security kaam me sabse zyada kaam aati hai — kis order me seekhna
hai, wo bhi diya hai.

---

## 1. Python — sabse zyada kaam ki

**Kis kaam ke liye:** Script likhna, automation, apne system ki jaanch
ke liye chhote tool banana, log file padhna, data saaf karna.

**Example — apni website ka jawab check karna (sirf apni site par):**

```python
import requests

# Sirf apni website ka address yahan rakho
jawab = requests.get("https://meri-website.example", timeout=10)
print("Status code:", jawab.status_code)   # 200 matlab site chal rahi hai
print("Server header:", jawab.headers.get("Server"))
```

**Example — password majboot hai ya nahi, khud jaanchna:**

```python
def password_majboot(p):
    return len(p) >= 12 and any(c.isdigit() for c in p) and any(c.isupper() for c in p)

print(password_majboot("meraPass123456"))  # True
print(password_majboot("1234"))            # False — kamzor hai
```

**Practice:** Apni ek log file banao, Python se padho aur ginno ki
"error" shabd kitni baar aaya.

---

## 2. Bash / Shell — Linux chalana

**Kis kaam ke liye:** Linux command chalana, chhoti script jodna,
file dhundhna, permission dekhna. Termux me bhi yahi chalta hai.

```bash
ls -la                 # file aur unki permission dekho
pwd                    # abhi kis folder me ho
grep "error" log.txt   # file me "error" wali line dhundho
chmod 600 secret.txt   # file sirf apne liye rakho, dusre na padh sakein
```

**Example — roz ka backup script:**

```bash
#!/bin/bash
tar -czf backup-$(date +%F).tar.gz ~/meri-files
echo "Backup ho gaya"
```

**Practice:** Termux me `ls`, `cd`, `mkdir`, `grep` chalakar dekho.

---

## 3. JavaScript — website security samajhna

**Kis kaam ke liye:** Website browser me kaise chalti hai ye samajhna.
XSS jaisi kamzori tab hoti hai jab website user ka likha hua bina
saaf kiye page par dikha deti hai — isiliye rokna seekhna zaroori hai.

**Galat tarika (khatarnak):**

```javascript
// User ka likha seedha HTML me dalna — koi script bhi ghusa sakta hai
box.innerHTML = userKaNaam;
```

**Sahi tarika (surakshit):**

```javascript
// textContent hamesha sirf text dikhata hai, code nahi chalata
box.textContent = userKaNaam;
```

**Yaad rakho:** User se aaya data kabhi bharosa mat karo. Page par
dikhane se pehle use text ki tarah rakho, HTML ki tarah nahi.

**Practice:** Apni chhoti website banao, naam wala box rakho aur
`textContent` se dikhao.

---

## 4. SQL — database security samajhna

**Kis kaam ke liye:** Database me data rakhna aur nikalna. SQL
injection tab hota hai jab user ka likha seedha query me jod diya
jaye — rokna seekhna hi asli kaam hai.

**Galat tarika (khatarnak):**

```python
# User ka likha seedha query me jodna — injection ka rasta
query = "SELECT * FROM users WHERE naam = '" + naam + "'"
```

**Sahi tarika (surakshit) — parameterized query:**

```python
# ? wali jagah par data alag se jata hai, query ka hissa nahi banta
cursor.execute("SELECT * FROM users WHERE naam = ?", (naam,))
```

**Yaad rakho:** Query aur data hamesha alag rakho. Yahi ek niyam
SQL injection ko rok deta hai.

**Practice:** SQLite me chhoti table banao, parameterized query se
data dalo aur nikalo.

---

## 5. C / C++ — system level, advanced stage par

**Kis kaam ke liye:** Memory kaise kaam karti hai ye samajhna.
Buffer overflow jaisi kamzori tab hoti hai jab program jagah se
zyada data likh deta hai. Ye advanced hai — Python aur Linux ke
baad hi idhar aana.

**Surakshit likhne ka example:**

```c
#include <stdio.h>
#include <string.h>

int main() {
    char naam[20];
    // strncpy jagah ki seema ke andar hi likhta hai
    strncpy(naam, "Boss", sizeof(naam) - 1);
    naam[sizeof(naam) - 1] = '\0';
    printf("Naam: %s\n", naam);
    return 0;
}
```

**Yaad rakho:** `strcpy` jaisi bina-seema wali cheez se bacho,
hamesha seema wali (`strncpy`, `snprintf`) use karo.

---

## 6. Networking — sab ke neeche ki neev

Language ke saath ye teen cheezein zaroor samjho:

| Cheez | Matlab | Example |
|---|---|---|
| TCP/IP | Computer aapas me baat kaise karte hain | Har device ka IP address hota hai |
| HTTP | Website ka request/response | Browser mangta hai, server jawab deta hai |
| DNS | Naam ko IP me badalna | `example.com` → number wala address |

**Web kaise kaam karta hai:**

```text
Browser  --request-->  Server
Browser  <--response-- Server   (HTML page wapas aata hai)
```

**Apne device par try karo (Termux/Linux):**

```bash
ping -c 3 example.com     # server jawab de raha hai ya nahi
curl -I https://example.com   # sirf header dekho, status code samjho
```

---

## Seekhne ka order

1. **Linux command line** (Bash) — roz 15 minute
2. **Python** — script aur automation
3. **Networking** — TCP/IP, HTTP, DNS
4. **JavaScript + SQL** — website aur database ki suraksha
5. **C/C++** — sabse aakhir me, advanced stage par

Saath me practice lab: TryHackMe (beginner ke liye best),
HackTheBox, PortSwigger Web Security Academy — ye sab permission
wale lab hain, yahan try karna legal hai.

## Kabhi nahi karna

- Bina permission kisi ki website/app/account test karna
- Password cracker, exploit ya malware banana ya chalana
- Dusre ka data nikalna, bechna ya failana
- Kamzori mile to chhupana — sahi rasta hai report karna
  (bug bounty: HackerOne, Bugcrowd, Intigriti)
