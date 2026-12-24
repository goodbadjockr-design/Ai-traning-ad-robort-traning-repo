# 21 - Security Advanced (High Level)

File 12 me basics the. Ye bade app wali suraksha hai - jahan ek galti se lakhon user ka data ja sakta hai.

## Hamle ke aam tareeke aur bachaav
- **SQL Injection** - user ke likhe se database ka hukum badal dena. Bachaav: parameterized query, user ka data kabhi seedha query me mat jodo.
- **XSS** - dusre ke page me apna script ghusana. Bachaav: user ka text dikhane se pehle escape karo.
- **CSRF** - login wale user se bina jaane kaam karwana. Bachaav: CSRF token, SameSite cookie.
- **Brute force** - password baar-baar try karna. Bachaav: rate limit, kuch galat try par rok, 2-step verification (2FA).
- **API key leak** - key code/GitHub me dal di to koi bhi use karega, bill tumhara. Bachaav: key sirf server par, environment variable me, leak ho to turant badlo.

## Password aur login ka sahi tareeka
- Password kabhi seedha mat rakho - **hash** karke rakho (bcrypt/argon2), namak (salt) ke saath.
- Login token (JWT/session) ki umar chhoti rakho, chori ho to band karne ka rasta rakho.
- Har user ko sirf utni hi taakat do jitni chahiye (least privilege). Admin wala darwaza sabke liye mat kholo.
- Dusre ka data mangne par har baar jaancho: "ye data is user ka hai bhi ya nahi?" (IDOR hamla yahi se hota hai).

## Bade app wale rule
- **HTTPS har jagah** - bina iske data raste me padha ja sakta hai.
- User se aaya har data shak ki nazar se dekho: type, size, lambai jaancho (input validation).
- Galti ka message user ko zyada mat batao - andar ki baat bahar wale ke kaam ki hai.
- Library/package update rakho, purani me jaani hui kamzori hoti hai.
- Backup bhi surakshit jagah, warna hamlaawar wahi se data le jayega.
- Kanoon yaad rakho: dusre ke system me bina ijazat ghusna jurm hai. Suraksha seekhna hai to apne app par, ya bug bounty wale program me ijazat ke saath.

## Practice
1. Apne kisi purane code me dekho: koi key/password code me to nahi likha?
2. Socho: tumhare app me user dusre user ka data kaise mang sakta hai? Wo rasta band karo.
