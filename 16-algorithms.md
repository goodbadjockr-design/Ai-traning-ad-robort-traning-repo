# 16 - Algorithms (High Level)

Algorithm matlab: kaam karne ka sahi aur tez tareeka. Ek hi kaam 1 second me bhi hota hai aur 1 ghante me bhi - fark algorithm ka hai.

## Big-O: tez kitna hai, ye napna
- **O(1)** - turant. Dictionary me naam dhundhna.
- **O(log n)** - bahut tez. Binary search: aadha-aadha kaat kar dhundhna.
- **O(n)** - ek-ek karke sab dekhna.
- **O(n log n)** - achhi sorting (merge sort, quick sort).
- **O(n^2)** - slow. Har ek ko har ek se milana. Bade data par mat chalao.

## Zaroor aane chahiye
- **Binary Search** - sorted list me beech se dhundho.
- **Sorting** - merge sort, quick sort ka idea.
- **Hash Map** - naam se turant cheez milna, sabse kaam ka hathiyaar.
- **Two Pointers / Sliding Window** - list me jodi ya hissa dhundhna bina dohra loop.
- **Recursion + Dynamic Programming** - badi problem ko chhoti me todo, jawab yaad rakho, dobara mat gino.
- **Graph (BFS/DFS)** - doston ka jaal, raste dhundhna (map app yahi hai). Dijkstra = sabse chhota rasta.
- **Greedy** - har kadam par usi time ka best chunna, jab ye sahi baithe.

## Example: binary search (Python)
```python
def dhundho(list_, target):
    left, right = 0, len(list_) - 1
    while left <= right:
        mid = (left + right) // 2
        if list_[mid] == target:
            return mid
        elif list_[mid] < target:
            left = mid + 1
        else:
            right = mid - 1
    return -1
```
10 lakh number me bhi sirf ~20 kadam.

## Practice
1. Upar wala code chalao, 1 se 100 ki list me 73 dhundho.
2. Socho: list sorted na ho to binary search chalega? Kyun nahi?
3. Do number ki jodi jinka jod 10 ho - hash map se ek hi chakkar me dhundho.
