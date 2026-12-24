# Hacking kya hai, kaise hota hai, aur kaise bachein (defensive guide)

> **Golden rule:** Ye file sirf **bachav (defense)** ke liye hai. Isme koi attack, exploit, password cracker ya dusre ke account/system me ghusne ka code ya tarika nahi hai. Dusre ke system ko bina likhi permission test karna jurm hai — permission wali testing ke liye `25-permission-wali-security-testing.md` padho.

## 1. Hacking kya hai?

Hacking ka matlab hai kisi computer, phone, website ya account ki **suraksha tod kar bina permission andar jana** ya uska data badalna/churana.

Do prakar ke log hote hain:

| Prakar | Kaam | Kanoon |
|---|---|---|
| **Ethical hacker / security researcher** | Company ki **likhi permission** se kamzori dhoondhta hai aur report karta hai, taaki sudhaar ho | Legal — bug bounty me paisa bhi milta hai |
| **Criminal hacker** | Bina permission ghusta hai, paisa/data churata hai, account bechta hai | Jurm — jail aur jurmana ho sakta hai |

Dhyan do: **skill ek hi hai, farak permission ka hai.** Permission hai to suraksha ka kaam, permission nahi to jurm.

## 2. Hacking aam taur par kaise hoti hai? (samajhne ke liye)

Zyadaatar hacking koi film wali jaadu-giri nahi hoti. Attacker sabse kamzor darwaza dhoondhta hai — aur wo aksar **insaan** hota hai, computer nahi.

### a) Phishing — nakli page/link
Attacker bank, Instagram, courier ya sarkari office jaisa dikhne wala **nakli page** bana kar link bhejta hai (SMS, WhatsApp, email). Tum wahan password/OTP dalte ho, wo seedha attacker ke paas jata hai.
- Pehchan: link me spelling galat (`instagran`, `sbi-verify-xyz`), jaldi karne ka dabav ("account band ho jayega!"), ajeeb number se message.

### b) Kamzor ya dobara use kiya password
Password `123456`, janm-tithi, naam ya har jagah **ek hi password** — ek site se leak hua to attacker wahi password dusri site par try karta hai. Ise credential stuffing kehte hain.

### c) OTP / social engineering
Attacker phone karke bank/police/courier wala ban kar **OTP, PIN ya CVV** mangta hai. Yaad rakho: **bank kabhi OTP nahi mangta.** OTP matlab tumhare ghar ki chabi — jo mange, wahi chor hai.

### d) Nakli app / malware
Play Store ke bahar se APK, "free recharge", "game hack", "video call app" — inme chhupa software (malware) tumhara data, message aur OTP tak padh sakta hai. Screen-share app (AnyDesk/TeamViewer type) ajnabi ke kehne par lagana bhi isi me aata hai.

### e) Public Wi-Fi aur nakli hotspot
Railway/cafe ke free Wi-Fi par bank ka kaam karna risky hai. Attacker usi naam ka nakli hotspot bana kar beech me baith sakta hai.

### f) SIM swap
Attacker tumhare number ki dusri SIM nikalwa le to saare OTP uske paas jate hain. Achanak network band ho jaye aur wapas na aaye to turant company ko call karo.

### g) Software ki kamzori (bug)
Purana phone/app update na ho to uski jaani-pehchani kamzori se ghusna asaan hota hai. Isiliye update sabse sasta bachav hai.

### h) QR code / payment scam
"Paise lene ke liye QR scan karo aur PIN dalo" — **paise lene me kabhi PIN nahi lagta.** PIN dala matlab paise gaye.

## 3. Kaise pata chale ki hack ho gaya?

- Password sahi dalne par bhi login nahi ho raha
- Account se ajeeb post/message ja rahe hain jo tumne nahi bheje
- Login alert aaya kisi dusre shahar/device se
- Bank se bina kiye transaction ka SMS
- Phone achanak garam, battery jaldi khatm, ajeeb app dikhai dena
- Email me "password badla gaya" ka mail jo tumne nahi kiya

## 4. Bachav — roz ke niyam (sabse zaroori hissa)

### Password
1. Har account ka **alag, lamba password** (12+ akshar, shabdon ko jod kar jaise `mera-gaon-barish-42`)
2. Password yaad rakhne ke liye **password manager** use karo, copy me likh kar photo mat bhejo
3. Password, OTP, PIN, CVV **kisi ko mat do** — chahe wo bank wala bole ya dost

### 2FA (two-factor) har jagah ON
- Gmail, Instagram, WhatsApp, bank — sab par 2-step verification ON karo
- SMS OTP se behtar **authenticator app** hai; WhatsApp par PIN wala two-step zaroor lagao
- Recovery code kagaz par likh kar ghar me surakshit rakho

### Link aur app
- Link par click karne se pehle **address dhyaan se padho**; shak ho to khud app/website khol kar dekho, link se mat jao
- App sirf **Play Store / App Store** se lagao; bahar ke APK se bacho
- App ko permission dete waqt socho — torch app ko contacts kyun chahiye?
- Ajnabi ke kehne par screen-share app kabhi mat lagao

### Phone aur computer
- **Update** hamesha ON rakho (phone, app, browser)
- Screen lock (PIN/fingerprint) zaroor rakho
- Public Wi-Fi par bank/UPI ka kaam mat karo; karna pade to mobile data use karo
- Play Protect ON rakho, ajeeb app turant hatao
- Zaroori photo/document ka **backup** rakho (Google Drive ya dusri jagah)

### Paise wala bachav
- UPI PIN sirf paise **bhejne** me lagta hai, lene me nahi
- Bank ka number card ke peeche wala ya official website wala hi use karo, Google par mile number par bharosa mat karo
- Transaction SMS/alert ON rakho taaki turant pata chale

### Social media
- Profile me phone number, ghar ka pata, school/college ki jaankari public mat rakho
- Ajnabi ki friend request aur "prize jeeta hai" wale message par bharosa mat karo
- Apni photo se nakli account bane to report karo

## 5. Agar tum website/app banate ho — owner wala bachav

- Password kabhi saade text me mat rakho — **hashing** (bcrypt/argon2) use karo (`21-security-advanced.md`)
- Database query me **parameterized query** use karo, user ka likha seedha query me mat jodo
- Har jagah **HTTPS**, login par rate-limit (baar-baar galat try par rok)
- API key code me mat likho, secret jagah rakho; leak ho to turant badlo
- User ko utni hi permission do jitni zaroorat hai (least privilege)
- Log rakho aur backup test karo; honeypot ke liye `27-honeypot-hacker-pakadna.md` padho

## 6. Hack ho jaye to turant kya karein?

1. **Ghabrao mat, jaldi karo.** Dusre surakshit phone/computer se password badlo
2. Account ki settings me **"sab device se logout"** karo, 2FA ON karo
3. Bank/UPI me paisa gaya ho to turant bank ko call karke account/UPI **freeze** karao
4. **1930** par call karo (cyber fraud helpline) aur **cybercrime.gov.in** par complaint karo — jitni jaldi report, paisa rukne ka chance utna zyada
5. Saboot rakho: screenshot, SMS, transaction ID, number — mitao mat
6. Wahi password jahan-jahan use kiya tha, sab badlo
7. Doston ko bata do ki tumhare account se ajeeb message aaye to bharosa na karein

## 7. Practice (surakshit tarike se)

1. Aaj hi apne 3 sabse zaroori account (Gmail, WhatsApp, bank/UPI) par 2FA check karo — ON hai ya nahi
2. Ek purana kamzor password badal kar lamba, alag password rakho
3. Phone ke app list me dekho — jo app pehchante nahi, hata do
4. Ghar walon ko OTP wala niyam samjhao: "OTP koi mange to phone kaat do"
5. Seekhne ka legal rasta: TryHackMe / PortSwigger Academy jaise lab (`25-permission-wali-security-testing.md`)

## Yaad rakho

- Hacker sabse pehle **insaan ko** fasata hai, computer ko baad me
- Majboot alag password + 2FA + update + link par dhyaan = 90% bachav
- OTP/PIN mangne wala hamesha chor hai, chahe wo kuch bhi bole
- Permission ke bina testing jurm hai; permission ke saath wahi kaam naukri aur inaam deta hai
