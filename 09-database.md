# 09 - Database (Data hamesha ke liye rakhna)

App band hone par bhi data bacha rahe, iske liye database hai.
Register jaisa: har student ki ek line (row), har jaankari ka column.

## SQL - table wala database (MySQL, PostgreSQL, SQLite)
```sql
CREATE TABLE student (id INTEGER, naam TEXT, marks INTEGER);
INSERT INTO student VALUES (1, 'Bittu', 80);
SELECT naam, marks FROM student WHERE marks >= 33;
UPDATE student SET marks = 85 WHERE id = 1;
DELETE FROM student WHERE id = 1;
```
Yaad rakho: CREATE, INSERT, SELECT, UPDATE, DELETE = CRUD.

## NoSQL - document wala (Firebase Firestore, MongoDB)
```json
{"naam": "Bittu", "marks": 80, "subjects": ["Physics", "Maths"]}
```
Har user ka ek document, table ki bandish nahi. Mobile app me Firebase aam hai.

## Kab kaun sa?
- Paise/order jaisa pakka hisab -> SQL
- App ka user data, jaldi banana hai -> Firebase/NoSQL
- Phone ke andar chhota data -> SQLite

## Rule
1. Password kabhi seedha mat rakho, hash karke rakho.
2. User ka bheja data seedha SQL me mat ghusao (injection attack hota hai), hamesha parameter use karo.
3. Backup rakho.

## Practice
1. SQLite me student table banao, 3 naam dalo, SELECT karo.
2. 33 se kam marks wale dhundho.
