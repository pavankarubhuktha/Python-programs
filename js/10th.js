let n = 50
let r1 = []
let r2 = []
let r3 = []
let sum1 = 0
let sum2 = 0
let sum = 0
for (let i = 1; i <= n; i++) {
    console.log(i);

    if (i % 3 == 0) {
        r1.push(i)
    }
    else if (i % 5 == 0) {
        r2.push(i)
    }
    else if (i % 2 == 0) {
        sum1 = sum1 + i
    }
    else if(i % 2 != 0){
        sum2 += 1
    }
    else if(i % 3 == 0 && i % 5 == 0) {
        sum = sum + i
    }
}
console.log("Numbers divisible by 3:")
console.log(r1.join(" "))
console.log("Numbers divisible by 5:")
console.log(r2.join(" "))
console.log("Sum of even numbers:",sum1)
console.log("count of odd numbers:",sum2)
console.log("Sum of numbers divisible by both 3 and 5:",sum)