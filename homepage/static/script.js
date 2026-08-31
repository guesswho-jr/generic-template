const li = document.querySelectorAll(".link");
let active = document.getElementsByTagName("li")[0];

let delay = 200;
let edelay = 100;
let ndelay = 2000;
let i = 0;
let ci = 0;

active.classList.add("active");

li.forEach(item=>{
    item.style.listStyle = "none";
});
$("#promo").css({
    "padding-top":$("header").offset().top+130
});


var html = document.querySelector(".heading");
let cover = document.querySelector('.cover');



html.style.fontSize="80px";html.style.color="#fff";


    /* margin-left: 915px; */

if(window.innerWidth>768){
const greet = document.createElement("span");
greet.textContent="Template";
greet.classList.add("greet_big");

document.querySelector("ol").appendChild(greet);
}
let btn = document.querySelector(".join");
btn.onclick=()=>{
  window.location.href="/accounts/register";
}
// Burger animation
document.getElementById("burger").addEventListener("click",()=>{
  document.getElementById("ol").classList.toggle("slide");
})
