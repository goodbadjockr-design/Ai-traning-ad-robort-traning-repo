# 20 - AI Advanced (High Level)

File 14 me AI basics the. Ye usse aage ki baat hai: bade AI model asal me kaise bante aur kaam karte hain.

## LLM andar se
- **Token** - AI shabd nahi, chhote tukde (token) padhta hai. "Coding" = 1-2 token.
- **Transformer** - aaj ke sab bade model (ChatGPT, Claude, Gemini) isi design par hain. Iska dil hai **attention**: har shabd dusre shabdon ko dekh kar samjhta hai ki kis par dhyan dena hai.
- **Training ke 3 kadam**: (1) Pre-training - arabon page padhkar bhasha seekhna, (2) Fine-tuning - achhe jawab ke example se sudharna, (3) RLHF - insaan ki pasand se sikhana ki kaun sa jawab behtar hai.
- **Context window** - ek baar me kitna yaad rakh sakta hai. Isse bahar ki baat bhool jata hai.

## AI ko apne kaam me lagana
- **Prompt engineering** - saaf hidayat, example dena, kadam-dar-kadam sochne ko kehna = behtar jawab.
- **RAG** - AI ko apni file/database se jod do, taaki wo tumhare data se jawab de, andaze se nahi.
- **Embeddings + Vector search** - matlab ke hisab se dhundhna, sirf shabd milana nahi.
- **Fine-tuning vs RAG** - naya data sikhana hai to RAG sasta; bolne ka dhang badalna hai to fine-tuning.
- **Agent** - AI jo sirf jawab nahi deta, tool chala kar kaam bhi karta hai (file padhna, code chalana). Har kadam par jaanch zaroori, warna galti bhi tez hogi.

## Sachhi baatein (jhoothi ummeed nahi)
- AI galat baat bhi pure yakeen se bol sakta hai (hallucination) - zaroori baat hamesha jaancho.
- ChatGPT level ka model banana arabon rupaye aur hazaaron bade computer (GPU) ka kaam hai. Ye repo padhkar koi AI khud train nahi hoga - ye insaan/AI ko coding sikhane ki kitab hai.
- Chhota model phone/laptop par chal sakta hai (open-source model), seekhne ke liye wahi sahi rasta hai.
- Dusre ka data/code bina ijazat training me mat dalo - kanoon aur imaandari dono ki baat hai.

## Practice
1. Ek hi sawal ko 3 tareeke se poochho (chhota, example ke saath, kadam-dar-kadam) - jawab ka fark dekho.
2. Socho: tumhare app me RAG kahan kaam aayega?
