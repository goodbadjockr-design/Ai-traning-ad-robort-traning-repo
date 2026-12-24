# Permission Wali Security Testing (Legal)

> Niyam sabse pehle: **bina likhi permission ke kisi ke system, account ya website ko test karna jurm hai** — chahe niyat achhi ho. Password cracker, exploit, malware ya dusre ke account me ghusne ka code is repo me nahi hai aur nahi hoga. Security seekhna hai to sirf teen jagah: (1) apna khud ka system, (2) permission wala program (bug bounty), (3) practice lab jo isi kaam ke liye bane hain.

## 1. Permission aur scope kya hota hai

- **Permission** matlab malik ki saaf, likhi hui haan — kya test kar sakte ho, kab, aur kis par.
- **Scope** matlab seema: kaun si website/app/domain test ke andar hai, kaun si bahar. Scope ke bahar wala hissa chhoona bhi galat hai, chahe wahi company ka ho.
- Scope me aksar ye likha hota hai: test karne wale domain, mana kiye gaye kaam (jaise dusre user ka data dekhna, service band karna/DoS, social engineering), aur report kahan bhejni hai.
- Shaq ho to pehle poochho, test baad me. "Maine socha permission hai" koi bachaav nahi hai.

## 2. Bug bounty — legal rasta

- Badi companies khud kehti hain: "hamari site me kamzori dhoondho, batao, inaam lo." Ise **bug bounty program** kehte hain.
- Mashhoor platform: HackerOne, Bugcrowd, Intigriti. Har program ka apna scope page hota hai — pehle use poora padho.
- Program ke niyam: sirf scope wali cheez test karo, dusre user ka data mat dekho/sambhalo, kamzori milte hi ruk jao aur report karo, jab tak company theek na kare tab tak baat public mat karo.
- Inaam kamzori ki gambhirta par milta hai; har report par paisa milega ye pakka nahi. Jhoothi ya dohraayi report se account band ho sakta hai.

## 3. Apne system ko test karna

Apni cheez par seekhna sabse surakshit hai:

- Apni website/app ka login, form aur setting khud parakhna: galat input dene par kya hota hai, bina login ke andar wala page khulta hai kya.
- Apne phone/computer ki setting: purane app, kamzor password, khule permission.
- Practice lab: PortSwigger Web Security Academy, TryHackMe, Hack The Box — ye isi seekhne ke liye bane hain, in par practice legal hai kyunki ye permission dete hain.
- Apne banaye chhote program me jaan-boojh kar kamzori rakho, phir use theek karo — seekhne ka sabse achha tarika.

## 4. Password majboot kaise rakhein

- Lamba password rakho (12+ akshar), har account ka alag.
- Ek hi password har jagah = ek site leak, sab account khatre me.
- Password manager use karo, taaki yaad rakhne ki tension na ho.
- **2FA (do kadam wala login)** har zaroori account par on karo — password chori ho jaye tab bhi account bachta hai.
- Apna password/OTP kisi ko mat do, chahe woh company ka aadmi bankar maange — asli company kabhi nahi maangti.
- Apne password ki taakat khud parakhni ho to sirf apne password par, apne system par — dusre ke password par koshish karna jurm hai.

## 5. Report kaise likhein

Achhi report wahi jo padhne wala dobara wahi kamzori dekh sake:

1. **Title** — ek line me kamzori kya hai aur kahan hai.
2. **Scope** — kis domain/page par mili (scope ke andar tha ye dikhao).
3. **Steps** — 1, 2, 3 karke wahi kaam dobara karne ka tarika.
4. **Asar (impact)** — isse kya nuksaan ho sakta hai, sach me jitna hai utna hi likho, badha-chadha kar nahi.
5. **Saboot** — screenshot/video, lekin dusre user ka asli data kabhi mat lagao; apna test account use karo.
6. **Sudhaar ka sujhaav** — theek kaise ho sakta hai, ek-do line.

Report bhejkar jawab ka intezaar karo. Company theek kare to dhanyavaad bolo; public me tabhi likho jab program ijazat de.

## 6. Kya kabhi nahi karna

- Bina permission kisi ki site/account/system test karna.
- Dusre ka data dekhna, download karna ya baantna — kamzori milne par bhi nahi.
- Service band karna (DoS), spam, ya logon ko dhokha dekar password lena (phishing/social engineering).
- Kamzori ko bechna ya dhamki dekar paisa maangna — ye seedha jurm hai.

## Practice

1. PortSwigger Academy ka ek beginner lab poora karo aur apne shabdon me likho kamzori kya thi.
2. Apne kisi ek account par 2FA on karo aur password lamba + alag karo.
3. Ek nakli (apni banayi) kamzori par upar wale format me report likho.
