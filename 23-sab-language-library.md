# Sab Language ki Library — Basic se High Level

Library matlab ready-made code ka dabba. Khud sab likhne ke bajaye library bulao, kaam ho gaya.
Har language me do type ki library hoti hai:
1. **Standard library** — language ke saath free aati hai, install nahi karna.
2. **Bahari library** — alag se install karni padti hai (package manager se).

---

## 1. C Language

C me library ko **header file** kehte hain, `#include` se bulate hain.

| Header | Kaam |
|---|---|
| `stdio.h` | printf, scanf — screen par likhna/padhna |
| `stdlib.h` | malloc, free, rand — memory aur number |
| `string.h` | strlen, strcpy — text (string) ka kaam |
| `math.h` | sqrt, pow — ganit |

```c
#include <stdio.h>
#include <string.h>
int main() {
    char naam[] = "Boss";
    printf("Naam: %s, lambai: %d\n", naam, (int)strlen(naam));
    return 0;
}
```
Chalana: `gcc program.c -o program && ./program`

## 2. C++

C++ me standard library ko **STL** kehte hain.

| Header | Kaam |
|---|---|
| `iostream` | cout, cin — likhna/padhna |
| `vector` | badhne wali list |
| `string` | text |
| `algorithm` | sort, search |
| `map` | naam se value dhundhna (dictionary jaisa) |

```cpp
#include <iostream>
#include <vector>
#include <algorithm>
using namespace std;
int main() {
    vector<int> number = {5, 2, 8, 1};
    sort(number.begin(), number.end());
    for (int n : number) cout << n << " ";
    return 0;
}
```
Chalana: `g++ program.cpp -o program && ./program`

## 3. C# (C-Sharp)

C# me library ko **namespace** kehte hain, `using` se bulate hain. Package manager: **NuGet**.

| Namespace | Kaam |
|---|---|
| `System` | Console, Math — basic |
| `System.Collections.Generic` | List, Dictionary |
| `System.IO` | file padhna/likhna |
| `System.Text.Json` | JSON ka kaam |

```csharp
using System;
using System.Collections.Generic;
class Program {
    static void Main() {
        var dost = new List<string> {"Ram", "Shyam"};
        dost.Add("Mohan");
        Console.WriteLine(string.Join(", ", dost));
    }
}
```

## 4. Java

Java me library ko **package** kehte hain, `import` se bulate hain. Package manager: **Maven / Gradle**.

| Package | Kaam |
|---|---|
| `java.util` | ArrayList, HashMap, Scanner |
| `java.io` | file ka kaam |
| `java.net` | internet/API |
| `java.time` | date/time |

```java
import java.util.ArrayList;
public class Main {
    public static void main(String[] args) {
        ArrayList<String> list = new ArrayList<>();
        list.add("Boss");
        list.add("Sunny");
        System.out.println(list);
    }
}
```
Chalana: `javac Main.java && java Main`

## 5. Python

Package manager: **pip** (`pip install naam`).

| Library | Kaam | Type |
|---|---|---|
| `json` | JSON padhna/likhna | standard |
| `os`, `sys` | file/folder, system | standard |
| `requests` | website/API se data | bahari |
| `pandas` | table data (Excel jaisa) | bahari |
| `numpy` | tez ganit/array | bahari |
| `flask` | website ka backend | bahari |

```python
import json
data = {"naam": "Boss", "kaam": "coding"}
print(json.dumps(data))
```

## 6. JavaScript

Package manager: **npm** (`npm install naam`). Browser me bhi chalta hai, Node.js me bhi.

| Library | Kaam |
|---|---|
| `fetch` (standard) | API se data lena |
| `express` | website ka backend/server |
| `react` | website ka hissa (UI) banana |
| `axios` | API call asaan tareeke se |

```javascript
const number = [5, 2, 8, 1];
number.sort((a, b) => a - b);
console.log(number); // [1, 2, 5, 8]
```

## 7. Kotlin (Android app)

Package manager: **Gradle**. Java ki library bhi chalti hai.

| Library | Kaam |
|---|---|
| `kotlin.collections` | list, map |
| `kotlinx.coroutines` | ek saath kai kaam (async) |
| `retrofit` | API se data |
| `room` | phone ke andar database |

```kotlin
fun main() {
    val number = listOf(5, 2, 8, 1)
    println(number.sorted())
}
```

## 8. Rust

Package manager: **Cargo**, library ko **crate** kehte hain.

| Crate | Kaam |
|---|---|
| `std` (standard) | file, text, list (Vec) |
| `serde` | JSON ka kaam |
| `reqwest` | API se data |
| `tokio` | async kaam |

```rust
fn main() {
    let mut number = vec![5, 2, 8, 1];
    number.sort();
    println!("{:?}", number);
}
```

## 9. PHP (website)

Package manager: **Composer**.

| Library | Kaam |
|---|---|
| standard function | `json_encode`, `strlen` |
| `laravel` | poori website banane ka framework |
| `guzzle` | API call |

```php
<?php
$data = ["naam" => "Boss"];
echo json_encode($data);
```

## 10. Go

Package manager: **go mod**.

| Package | Kaam |
|---|---|
| `fmt` | likhna/padhna |
| `net/http` | website server |
| `encoding/json` | JSON |

```go
package main
import "fmt"
func main() {
    fmt.Println("Namaste Boss")
}
```

---

## Library chunne ke niyam (har language me)

1. Pehle standard library dekho — free hai, surakshit hai.
2. Bahari library lo to dekho: kitne log use karte hain, last update kab hua.
3. Password/API key library ke code me mat likho.
4. Library ka naam aur version note rakho, taaki baad me wahi mile.
5. Ek kaam ke liye ek hi library — zyada library = zyada bojh, zyada khatra.

## Practice

1. C me `string.h` se apne naam ki lambai nikalo.
2. Java me ArrayList me 5 dost ke naam dalo aur print karo.
3. Python me `json` se apna naam-kaam wala data banao.
4. JavaScript me number ki list sort karo.
