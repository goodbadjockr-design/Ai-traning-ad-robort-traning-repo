# 18 - Cloud (High Level)

Cloud matlab: dusri company ke bade computer kiraye par lena (AWS, Google Cloud, Azure, Firebase). Apna server kharidne ki tension nahi, jitna use utna paisa.

## Cloud ki seedhi
- **IaaS** - khaali computer kiraye par (AWS EC2). Sab tum sambhalo.
- **PaaS** - ready jagah, sirf code dalo (Render, Railway, Vercel, Netlify).
- **SaaS** - ready app use karo (Gmail, Firebase Auth).
- **Serverless** - code sirf tab chale jab kaam aaye, bill bhi tabhi (AWS Lambda, Cloud Functions).

## Kaam ke hisse
- **Compute** - code chalane ki jagah.
- **Storage** - file/photo rakhna (S3, Firebase Storage).
- **Database** - cloud wala SQL/NoSQL, backup apne aap.
- **CDN** - duniya bhar me copy, user ke paas se mile.
- **Auto-scaling** - bheed badhe to server apne aap badhein, ghate to kam - bill bache.

## Paisa bachane ke rule (sabse zaroori)
- Free tier se shuru karo, card lagane se pehle limit/budget alert pakka lagao.
- Jo use nahi ho raha, band karo - chalta server = chalta bill.
- Badi file/video cloud par rakhne se pehle size ghatao.
- Ek galti se lakhon ka bill aa sakta hai: API key leak + koi tumhare cloud par mining kar le. Key hamesha chhupao (file 21 dekho).

## Chhote app ke liye sahi chunav
- Website: Vercel/Netlify (free).
- App backend + login + database: Firebase (free tier bada hai).
- Bada hone lage tab AWS/GCP socho, pehle din nahi.

## Practice
1. Ek chhoti website Vercel ya Netlify par free deploy karo.
2. Cloud dashboard me budget alert lagana seekho - bina iske aage mat badho.
