// Pehla program — Rust
// Chalane ke liye play.rust-lang.org par paste karke Run dabao.

fn ghatao(a: i32, b: i32) -> i32 {
    a - b
}

fn main() {
    let umar = 19;
    if umar >= 18 {
        println!("Vote de sakte ho");
    } else {
        println!("Abhi nahi");
    }
    println!("20 - 10 = {}", ghatao(20, 10));
    for i in 1..=5 {
        println!("Ginti: {}", i);
    }
}
