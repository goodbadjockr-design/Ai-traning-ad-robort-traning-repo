# Honeypot — Hacker ko pakadna (sirf apne server par, defensive)

> **Golden rule:** Honeypot sirf **apne khud ke server/website** par lagao. Dusre ke system par fake server, trap link ya jaal bichhana galat hai. Is file me koi attack, doxxing ya badla lene ka code nahi hai — sirf apni suraksha, saboot (log) jama karna aur report karna sikhaya gaya hai.

## Honeypot kya hota hai?

Honeypot ek **nakli (fake) darwaza** hai jo tum apne server par jaan-bujh kar khula chhodte ho — jaise ek nakli admin login page jo asal me kahin nahi jata. Asli user wahan kabhi nahi jayega, lekin jo attacker ghusne ki koshish karega, wo usi nakli darwaze par aayega. Tum chup-chaap **log (record)** kar lete ho ki kab, kis IP se, kya koshish hui. Ye saboot police/report ke kaam aata hai.

Samjho: ghar ke asli darwaze par majboot tala, aur bagal me ek nakli darwaza jiske peeche camera laga hai. Chor nakli darwaze par aayega, camera me aa jayega.

## Kaise kaam karta hai — step by step

### Step 1: Asli server majboot karo pehle
Honeypot baad me, pehle asli suraksha:
- Majboot password + 2FA (two-factor) har account par
- Software update rakho
- Jo port/service kaam ka nahi, band karo
- Backup rakho

### Step 2: Nakli page/endpoint banao (apne server par)
Apni website par ek aisa page rakho jo asli user ko dikhai hi na de, jaise `/admin-old` ya `/wp-login.php` (agar tumhari site WordPress nahi hai to ye page nakli hai). Jo bhi wahan aaye, samjho koi ghusne ki koshish kar raha hai.

Chhota example (Python Flask — sirf log karna, koi asli login nahi):

```python
from flask import Flask, request
import datetime

app = Flask(__name__)

@app.route('/admin-old', methods=['GET', 'POST'])
def honeypot():
    # Sirf record karo — koi asli password check nahi hota
    with open('honeypot.log', 'a') as f:
        f.write(f"{datetime.datetime.now()} IP={request.remote_addr} "
                f"method={request.method} path={request.path}\n")
    return "Page not found", 404

if __name__ == '__main__':
    app.run(port=5000)
```

Dhyan do: ye code **kisi ka password nahi leta**, sirf ye likhta hai ki kis IP se, kab koshish hui. Nakli page par asli jaisa login form bana kar logo ke password churana phishing hai — wo kabhi mat karo.

### Step 3: Log surakshit rakho
- Log file me time, IP address, kya manga gaya (path), browser ki jaankari (user-agent) likho
- Log ko alag jagah backup karo, taaki attacker mita na sake
- Log me apne asli user ka password ya personal data kabhi mat likho

### Step 4: IP se kya pata chalta hai — aur kya nahi
- IP address se sirf **internet company (ISP) aur lagbhag shahar/area** pata chalta hai
- IP se kisi ka naam, ghar ka pata ya photo **nahi** milta — ye jaankari sirf police ISP se kanooni tarike se le sakti hai
- Attacker aksar VPN/proxy use karta hai, to IP nakli bhi ho sakta hai
- Kisi ke IP ko public me dalna ya use dhamkana galat hai — saboot police ko do, khud badla mat lo

### Step 5: Report karo
Saboot mile to:
1. **Cyber Crime portal:** cybercrime.gov.in par complaint karo, log file saboot ke roop me lagao
2. **1930** par call karke cyber fraud ki report kar sakte ho
3. Apne hosting/server company ko bhi batao — wo us IP ko block kar sakti hai
4. Apne server par us IP ko firewall se block kar do

## Kya kabhi nahi karna
- Dusre ke system/account me ghusna, chahe wo hacker hi kyun na ho — ye bhi jurm hai
- Kisi ko fake link bhej kar uski jaankari nikalna (phishing)
- IP se kisi ki personal jaankari dhoondh kar public karna (doxxing)
- Attacker ke computer par ulta attack karna ("hack back")
- Bina permission kisi aur ke server par honeypot lagana

## Practice (apne device par)
1. Upar wala Flask example apne phone/computer par chalao
2. Browser me `http://127.0.0.1:5000/admin-old` kholo
3. `honeypot.log` file khol kar dekho — tumhari apni koshish record ho gayi hogi
4. Samjho: asal server par yahi log attacker ki koshish dikhayega

## Yaad rakho
Honeypot ka kaam **pakadna aur saboot dena** hai, saza dena nahi. Saza kanoon deta hai. Tumhara kaam: asli darwaza majboot, nakli darwaze par camera (log), aur saboot police ko.
