# Library Guide — JSON, requests, pandas, numpy, Flask, hashcat

Library matlab dusro ka banaya taiyaar code, jo tum apne program me
`import` karke use kar sakte ho. Har kaam khud likhne ki zarurat nahi.

## 1. JSON — data ka format

JSON data likhne ka sabse aam format hai. API aur file me yahi chalta hai.

```json
{"naam": "Boss", "umar": 19, "skills": ["python", "video editing"]}
```

Python me:

```python
import json

data = {"naam": "Boss", "umar": 19}
text = json.dumps(data)          # Python -> JSON text
wapas = json.loads(text)         # JSON text -> Python
print(wapas["naam"])             # Boss

# File me save / file se padhna
with open("data.json", "w") as f:
    json.dump(data, f)
with open("data.json") as f:
    data = json.load(f)
```

Isi repo ki `data/train.jsonl` bhi JSON hi hai — har line ek JSON.

## 2. requests — internet se data mangna

Website/API ko request bhejkar data lene ke kaam aata hai.
Install: `pip install requests`

```python
import requests

jawab = requests.get("https://api.example.com/users")
print(jawab.status_code)   # 200 matlab sahi
data = jawab.json()        # JSON data Python me badal gaya
```

Dhyan: sirf wahi API use karo jinki permission ho. API key secret rakho,
GitHub par kabhi mat dalo.

## 3. numpy — number ki tez ginti

Bade number wale hisaab (list par jod-ghata, average) ke liye.
Install: `pip install numpy`

```python
import numpy as np

number = np.array([10, 20, 30, 40])
print(number.sum())    # 100
print(number.mean())   # 25.0  (average)
print(number * 2)      # [20 40 60 80]
```

AI/ML ki neev yahi hai — model ke number numpy jaise array me rehte hain.

## 4. pandas — table wala data

Excel jaisi table (row-column) ko padhne aur saaf karne ke liye.
Install: `pip install pandas`

```python
import pandas as pd

table = pd.DataFrame({
    "naam": ["A", "B", "C"],
    "number": [80, 65, 90],
})
print(table)
print(table["number"].mean())        # average number
print(table[table["number"] > 70])   # 70 se zyada wale
```

CSV file padhna: `pd.read_csv("data.csv")`

## 5. Flask — chhoti website/backend banana

Python se website ka backend (server) banane ki library.
Install: `pip install flask`

```python
from flask import Flask

app = Flask(__name__)

@app.route("/")
def home():
    return "Namaste Boss!"

@app.route("/api/hello")
def hello():
    return {"message": "hello"}

app.run(port=5000)
```

Phir browser me `http://127.0.0.1:5000` kholo to page dikhega.
Asli website ke liye iske saath database aur security bhi lagti hai —
`12-security.md` aur `13-app-website-advanced.md` dekho.

## 6. hashcat — sirf legal jaankari

hashcat ek password-audit tool hai. Ye hash (password ka badla hua roop)
dekhkar ye parakhta hai ki password kitna majboot hai.

**Legal use sirf ye hai:**
- Apne khud ke system/account ki suraksha jaanchna
- Jahan likhit permission ho, wahan security testing (bug bounty / audit)
- Seekhne ke liye apne banaye hue test hash par practice

**Galat use:** dusro ke password todna, bina permission kisi account/system
me ghusna — ye jurm hai, is repo me iski vidhi nahi di jayegi.

Seekhne wali baat ye hai: kamzor password (jaise `123456`, naam, janm-din)
aasaani se toot jata hai, isliye lamba aur alag password rakho, 2FA lagao,
aur password hamesha hash karke rakho (`12-security.md` dekho).

## Kaun si library kab?

| Kaam | Library |
|---|---|
| Data save / API ka data | json |
| Internet se data mangna | requests |
| Number ki tez ginti | numpy |
| Table/CSV data | pandas |
| Website ka backend | Flask |
| Apne password ki majbooti jaanch | hashcat (sirf legal) |

## Practice

1. Apni jaankari ka JSON banao aur file me save karo.
2. `data/train.jsonl` ko Python me padhkar sawal gin kar dikhao.
3. numpy se 5 number ka average nikalo.
4. Flask se ek page banao jisme tumhara naam dikhe.
