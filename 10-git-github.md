# 10 - Git aur GitHub (Code ka hisab)

Git = code ki har tabdeeli ka record. Galti ho to purane version par wapas ja sakte ho.
GitHub = Git wala code internet par rakhna, dusron ke saath kaam karna.

## Roz ke command
```bash
git init                 # naya repo shuru
git status               # kya badla hai
git add .                # badlav chuno
git commit -m "pehla code"   # record karo
git push                 # GitHub par bhejo
git pull                 # GitHub se naya lao
git log                  # purane commit dekho
```

## Branch - alag rasta
Naya feature alag branch me banao, sahi ho to main me milao (merge).
```bash
git checkout -b naya-feature
git checkout main
git merge naya-feature
```

## Dhyan do
1. Password/API key kabhi commit mat karo.
2. Commit message saaf likho: kya badla aur kyu.
3. Roz chhota commit karo, mahine bhar ka ek saath nahi.
4. `.gitignore` me faltu file (build, cache) rakho.

## Practice
1. Ek repo banao, file dalo, commit, GitHub par push karo.
2. File badlo, dusra commit karo, `git log` dekho.
