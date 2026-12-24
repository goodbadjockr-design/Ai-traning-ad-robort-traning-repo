# 08 - API (Do program ki baat-cheet)

API matlab ek program dusre program se data mangta hai.
Restaurant me waiter jaisa: tum order dete ho, waiter kitchen se khana lata hai. API waiter hai.

## HTTP method (kaam ke type)
- GET - data lao (profile dekho)
- POST - naya data bhejo (account banao)
- PUT/PATCH - data badlo (naam change)
- DELETE - data hatao

## Example - Python se API call
```python
import requests
jawab = requests.get("https://api.example.com/users/1")
print(jawab.status_code)  # 200 matlab sahi
print(jawab.json())       # data dictionary me
```

## Status code yaad rakho
- 200 - sahi ho gaya
- 201 - naya ban gaya
- 400 - tumne galat bheja
- 401 - login nahi hai
- 404 - mila nahi
- 500 - server ki galti

## JSON - data ka format
```json
{"naam": "Bittu", "umar": 19, "student": true}
```

## API key
Kuch API me chabi (key) lagti hai. Key kabhi public code/GitHub par mat dalo, chori ho jayegi.

## Practice
1. Koi free public API se data lao aur print karo.
2. Galat URL par 404 dekho.
