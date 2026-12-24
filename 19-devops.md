# 19 - DevOps (High Level)

DevOps matlab: code likhne se lekar user tak pahunchane ka pura rasta automatic aur surakshit banana.

## CI/CD: automatic jaanch aur bhejna
- **CI (Continuous Integration)** - code push hote hi automatic test chalein. Test fail = aage nahi badhega. GitHub Actions yahi hai.
- **CD (Continuous Delivery/Deployment)** - test pass to naya version apne aap live.
- Fayda: haath se galti kam, har badlav ki jaanch pakki.

## Docker: dabbe me band app
- App + uski saari zaroorat ek "container" dabbe me band kar do.
- "Mere computer par chal raha tha" wali problem khatm - dabba har jagah ek jaisa chalega.
- **Kubernetes** - hazaaron dabbo ko sambhalne wala manager, sirf badi company ke kaam ka. Chhote app ko iski zaroorat nahi.

## Monitoring: nazar rakhna
- **Logs** - app ki diary, galti kahan hui ye bataye.
- **Metrics + Alert** - app slow/gira to turant khabar mile, user ke bolne se pehle.
- **Backup** - data ki copy alag jagah, aur wapas laakar test bhi karo. Bina test wala backup, backup nahi hota.

## Surakshit badlav ke tareeke
- Pehle chhote hisse user ko naya version do (canary), sab sahi to sabko.
- Kuch bigde to purana version turant wapas (rollback) - ye rasta pehle se taiyar rakho.
- Secret (password/key) code me kabhi nahi, environment variable / secret manager me.

## Practice
1. GitHub Actions se ek chhota workflow banao jo push par test chalaye.
2. Apne app ke liye socho: ye gir jaye to tumhe pata kaise chalega?
