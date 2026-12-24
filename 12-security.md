# 12 - Security (App ko surakshit rakhna)

## Sabse bade rule
1. **Password kabhi seedha mat rakho** - hash karo (bcrypt jaisa). Database chori ho to bhi password na mile.
2. **API key/secret code me mat likho** - environment variable me rakho, GitHub par kabhi push mat karo.
3. **User ke input par bharosa mat karo** - har input jaancho (khali hai? galat type? bahut lamba?).
4. **SQL injection se bacho** - query me parameter use karo, string jodkar query mat banao.
5. **HTTPS use karo** - data raste me koi padh na sake.
6. **Login ke baad permission jaancho** - dusre user ka data koi aur na dekh sake. Sirf button chhupana security nahi hai, server par bhi roko.
7. **OTP/password kabhi chat me mat mango/bhejo.**

## Aam hamle samjho
- **Phishing** - nakli page banakar password churana. URL hamesha jaancho.
- **Brute force** - baar-baar password try karna. Isiliye galat try par rok (rate limit) lagao.
- **XSS** - user ke likhe code ko page par chala dena. Input ko text samjho, code nahi.

## Practice
1. Apne purane code me dhundho: koi key/password likha hai kya?
2. Login form me khaali aur galat input test karo.
