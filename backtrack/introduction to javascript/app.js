// console.log('Hello Javascript');

// var let const

//var x = 30
//console.log(x + 23);

//let y = 'emekos'
//console.log(y);

//const PI = 32.147
// PI = 800

//a = 3; b = 5;

//{
  //  var x = 50
  //  console.log(x);
//}

//console.log((5 + 6) * 10);


let First_name = true
console.log(typeof(First_name));

// Operators
let num1 = 24
let num2 = 23
let result1 = num1+num2
console.log(result1);
let num3 = 24
let num4 = 23
let result2 = num3-num4
console.log(result2);
let num5 = 24
let num6 = 23
let result3 = num5*num6
console.log(result3);
let num7 = 24
let num8 = 23
let result4 = num7/num8
console.log(result4);
let num9 = 24
let num10 = 20
let result5 = num9%num10
console.log(result5);

// Assignment Operators
//Conditional /  comparison Operators
// == - equals to
// != - not equal to
// < - less than
// >- greater than
// >= - greater than or equal to
// <= - less than or equal to

// Logical Operators
// && - The and operator
// || - The or operator
// ! - The not operator 

let num_1 = 5;
let num_2 = 6;
console.log(num_1 != num_2)

eDonCut = false;
isChisomStillOn = true;
isRoyStillOn = true;
isBoy = false;

if (eDonCut == true && isRoyStillOn == true){
    console.log("True");
}
else{
  console.log("False");
}
console.log(! isBoy)

// Create some variable named a, b, c, d

// Perform a modulud operation on a % b and c % d
// Compare the result of both operations and print 
// response on your console.

let a = 11;
let b = 9;
let c = 7;
let d = 5;
let result_1 = a%b
console.log(result_1);
let result_2 = c%d
console.log(result_2);
if (result_1 == result_2){
  console.log("True")
}
else{
  console.log("False")
}

function nameofFunction(){
  console.log("My very first JS function")
}
nameofFunction()

// Create a function calculator that performs the basic arithmetic operations.

function calculator(a , b){
  add = a + b;
  console.log(add)
  sub = a - b;
  console.log(sub)
  div = a / b;
  console.log(div)
  mul = a * b;
  console.log(mul)
}
calculator(5 , 7)

//<-------------------------------------------------------------------------------------------->\\
// If statement: it allows you to comapre conditions.
// let name = "James";
// if (name == "Roy"){
//  console.log("It is I, Roy!!!");
// }
// else if(name == James){
//  console.log("It is I, James!");
// }
// else {
//  console.log("It is no I!")
// }

// Create a variable called username and pass a string value to it.
// Create another variable called password and pass a string value to it.
// Using your logical operators and the if statement, perform a simple
// validation to confirm if the username and password match.
// Note: You should create another usernaem and password variable that 
// will act as storage container for the inputed values of the username and password.


let username = "Mike"
let password = "Mike"

let user_name = "Mike"
let pass_word = "Mike"
if (user_name == username && pass_word == password){
  console.log("Login successful :)")
}
else {
  console.log("An error has occured :(")
}

// 20/09/2024

// Loops - The way we run code repeadedly

// for (let i = 0; i > 5; i++){
//   console.log("Give everyone here a dollar!.")
// }

persons = ["roy", "James", "Lebron", "Steven", "Henry", "Emmanuella"]
person = "Roy";


// console.log(typeof(person))

// console.log(typeof(persons))

for (i = 0; persons.length > i; i++){
    console.log(persons[i], "just gifted you $10k");
}

i = 0;

while (persons.length > i) {
    console.log(person[i], "just gifted you $10k");
    i++
}


names = ["Roy", "James", "Peter", "John", "Grace"];
console.log(names[2])

for (i = 10; i > names.length; i--) {
    console.log(i, "is decrementing over time.")
}
console.log(names[4])
names.push("Maria");
console.log(names);


// DOM manipulation
var title = document.getElementById('title');
var btn = document.getElementById('btn');
btn.addEventListener('click', ()=> {

  if (title.innerHTML == "The green galor") {
    title.innerHTML = "Glamour Gallery of Arts";
  }else{
    title.innerHTML = "The green galor";
  }
});




