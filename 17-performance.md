# 17 - Performance: App Tez Kaise Rakhein (High Level)

Slow app = user bhag gaya. Tez karna andaze se nahi, nap kar hota hai.

## Rule 1: Pehle napo, phir sudharo
- **Profiling** - dekho time asal me kahan ja raha hai: database? network? loop?
- Andaze se sudharna matlab bina dekhe dawa dena.

## Aam slow wajah aur ilaaj
- **Database query slow** - index lagao (kitab ke peeche wali suchi jaisa), sirf chahiye wala data mango, N+1 query band karo (1 query ki jagah 100 chhoti query).
- **Baar-baar wahi data** - cache lagao (Redis / memory cache).
- **Badi photo/video** - compress karo, chhota size pehle dikhao, CDN se do.
- **Ek-ek karke kaam** - jahan ho sake saath-saath (async/parallel) karo, jaise kai API ek saath bulana.
- **Bekaar loop** - algorithm badlo (file 16 dekho), hash map use karo.
- **Page bhari** - sirf chahiye wala code bhejo, lazy loading: jo dikhe wahi load ho.

## Napne wale number
- **Response time** - jawab kitni der me aaya (p95 dekho: 95% user ko kitna laga, sirf average dhokha deta hai).
- **Throughput** - ek second me kitne request sambhale.
- **Error rate** - kitne request fail hue.

## Golden rules
- Tez karne se pehle sahi chalana seekho - galat jawab tez milna bekaar hai.
- Ek baar me ek badlav, phir napo. Sab ek saath badla to pata nahi chalega kisne kaam kiya.
- User ke phone/net ko yaad rakho: gaon ke slow net par bhi chale, wahi asal tez hai.

## Practice
1. Apni kisi website/app ka load time napo, sabse bhari cheez kaun si hai?
2. Ek badi photo ko compress karke size ka fark dekho.
