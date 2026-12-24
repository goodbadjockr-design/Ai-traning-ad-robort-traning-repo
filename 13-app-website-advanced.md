# 13 - App / Website Advanced

## Website ke hisse
- **Frontend** - jo dikhta hai: HTML (dhancha), CSS (rang-roop), JavaScript (kaam).
- **Backend** - server par chalta hai: login, database, hisab. Python/Node/Java.
- **Database** - data rakhta hai (file 09 dekho).

## Responsive design
Website phone aur computer dono par sahi dikhe. Chhoti screen par menu button ban jata hai.
```css
@media (max-width: 600px) {
  .menu { display: none; }
}
```

## Performance (tez chalana)
1. Photo chhoti/compress karo, bada photo = slow page.
2. Ek saath sab mat lao, zarurat par lao (lazy load).
3. Cache rakho: baar-baar wahi data server se mat mango.

## Android app advanced
- **Activity/Screen** - har screen ek hissa.
- **State** - screen par abhi kya dikh raha hai (loading, data, error). Teeno sambhalo.
- **Offline** - internet na ho to purana data dikhao, crash mat karo.
- **Permission** - camera/location sirf zarurat par mango, wajah batao.

## Deploy (duniya ko dikhana)
Website ko server par dalna deploy hai: Netlify/Vercel (frontend), Render/Railway (backend). Deploy se pehle test (file 11) aur security (file 12) pakka karo.

## Practice
1. Apni website ko phone size par jaancho.
2. Ek page par loading aur error dono halat banao.
