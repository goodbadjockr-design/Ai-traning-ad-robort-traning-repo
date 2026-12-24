# Linux, Termux aur NetHunter — Library aur Command Guide

Linux ek operating system hai (jaise Windows, Android). Android bhi Linux kernel par bana hai. Termux phone par Linux jaisa terminal deta hai. Kali NetHunter phone par Kali Linux chalane ka platform hai — sirf apne device aur permission wali security testing ke liye.

## 1. Linux ke basic command

```bash
pwd            # abhi kis folder me ho
ls             # folder ki files dekho
ls -la         # chhupi files ke saath sab dekho
cd folder      # folder me jao
cd ..          # ek folder peeche jao
mkdir naya     # naya folder banao
touch file.txt # khaali file banao
cat file.txt   # file ka text dekho
cp a.txt b.txt # copy karo
mv a.txt b.txt # naam badlo / hatao jagah se
rm file.txt    # file delete (dhyan se, wapas nahi aata)
echo "Namaste" # screen par likho
clear          # screen saaf karo
```

## 2. File dhundhna aur text khojna

```bash
find . -name "*.py"     # python files dhundho
grep "error" log.txt    # file me shabd khojo
grep -r "TODO" .        # sab files me khojo
head -5 file.txt        # pehli 5 line
tail -5 file.txt        # aakhri 5 line
wc -l file.txt          # kitni line hain
```

## 3. Permission (chmod)

```bash
chmod +x script.sh   # file ko chalane layak banao
ls -l                # permission dekho: r=padho w=likho x=chalao
```

## 4. Termux — phone par Linux terminal

Termux Android app hai jo phone par Linux command chalata hai, bina root ke.

```bash
pkg update           # package list taza karo
pkg upgrade          # sab package update karo
pkg install python   # Python lagao
pkg install git      # Git lagao
pkg install nodejs   # Node.js lagao
pkg install nano     # text editor lagao
pkg list-installed   # lage hue package dekho
termux-setup-storage # phone storage ki permission do
```

Termux me kaam ki jagah: `~/` tumhara home folder hai. Phone ki files `~/storage/shared/` me milti hain (permission ke baad).

### Termux me Python chalana

```bash
pkg install python
python --version
python mera-program.py
pip install requests   # Python library lagao
```

## 5. Shell script — command ki file

Bahut saare command ek file me likh kar ek saath chalana hi shell script hai. File ka naam `.sh` par khatm hota hai.

```bash
#!/bin/bash
# ye comment hai, nahi chalega
naam="Boss"
echo "Namaste $naam"
for i in 1 2 3
do
  echo "Number $i"
done
if [ -f "data.txt" ]; then
  echo "File mil gayi"
else
  echo "File nahi hai"
fi
```

Chalana:

```bash
chmod +x script.sh
./script.sh
```

`examples/pehla-shell.sh` me chalne wala example hai.

## 6. Package manager — library lagana

Har Linux me software lagane ka apna tarika hai:

| System | Command |
|---|---|
| Termux | `pkg install naam` |
| Ubuntu/Debian | `sudo apt install naam` |
| Kali Linux | `sudo apt install naam` |
| Arch | `sudo pacman -S naam` |
| Python library | `pip install naam` |
| JavaScript library | `npm install naam` |

## 7. Kali NetHunter — sirf legal jaankari

Kali NetHunter, Kali Linux ka mobile version hai, jo security testing (penetration testing) seekhne ke liye bana hai.

- **Rootless version**: bina root ke Termux ke andar Kali chalta hai — seekhne ke liye yahi sahi hai.
- **Root version**: phone root karna padta hai — warranty aur security ka risk, bina samjhe mat karo.
- Isme security tools hote hain jo **sirf apne device, apni lab, ya likhit permission wale system** par chalane ke liye hain.
- Dusre ke phone, Wi-Fi ya account par bina permission tool chalana **galat aur kanoonan jurm** hai.
- Seekhne ka sahi rasta: apna purana phone/lab banao, TryHackMe/HackTheBox jaise practice platform use karo, pehle Linux command pakke karo.

## 8. Practice

1. Termux me `mkdir practice` karke usme `cd` karo, ek file banao aur `cat` se padho.
2. `examples/pehla-shell.sh` chalao aur naam badal kar phir chalao.
3. Apni ek script banao jo aaj ki date aur tumhara naam print kare (`date` command).
4. `pkg install python` karke ek chhota Python program phone par chalao.

## Yaad rakho

- `rm -rf` jaise command bina samjhe kabhi mat chalao — sab delete ho sakta hai.
- Internet se mili command copy-paste karne se pehle samjho wo karti kya hai.
- Linux seekhna hai to roz 5 command practice karo, ek hafte me terminal aasan lagne lagega.
