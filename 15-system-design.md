# 15 - System Design (High Level)

System design matlab: bada app kaise banaya jaye jo lakhon user sambhal sake, slow na ho, gire na.

## Pehle ye sawal poochho
1. Kitne user aayenge? (100 ya 10 lakh?)
2. Data kitna bada hoga? (photo, video, sirf text?)
3. Padhna zyada hoga ya likhna? (Instagram = padhna zyada)
4. Ek second bhi band chale to chalega ya nahi?

## Bade hisse (building blocks)
- **Load Balancer** - aane wale user ko alag-alag server par baantta hai, jaise dukaan par bheed ko kai counter par bhejna.
- **Cache (Redis)** - baar-baar manga data paas rakh lo, database tak jana hi na pade. Tez aur sasta.
- **Database** - SQL (pakka hisab, order/payment) ya NoSQL (tez, bada, badalta data). Kabhi ek database par sab bojh mat dalo.
- **Queue (Kafka/RabbitMQ)** - kaam line me lagao, peeche wala worker aaram se kare. Jaise video upload ke baad processing.
- **CDN** - photo/video user ke paas wale sheher ke server se do, door se nahi.
- **Microservices** - ek bada program todkar chhote hisse: login alag, payment alag, chat alag. Ek gire to sab na gire.
- **Sharding / Replication** - data ko kai database me baantna (sharding) aur uski copy rakhna (replication), taaki ek band ho to dusra chale.

## Golden rules
- Pehle simple banao, bada tab karo jab user sach me badhein. Pehle din se lakhon ki taiyari = paisa barbaad.
- Har hisse ke girne ka plan rakho: "ye band ho gaya to kya hoga?"
- Database sabse mehenga hissa hai - cache se use bachao.
- Ek hi kaam do baar ho jaye to nuksan na ho (idempotency) - payment me ye sabse zaroori hai.

## Example: chat app
User -> Load Balancer -> Chat Server -> Queue -> dusre user tak message. Purane message database me, online doston ki list cache me, photo CDN par.

## Practice
1. Ek chhoti dukaan ki website ka design kagaz par banao: user, server, database, cache kahan hoga?
2. Socho: 10 lakh user ek saath aa jayein to pehle kya girega? Use kaise bachoge?
