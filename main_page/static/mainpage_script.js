const greeter = document.getElementById("logo-img");
const greeter_img = document.querySelector(".intro-img");
const heading = document.querySelector(".intro-h1");
document.addEventListener("DOMContentLoaded",()=>{    
    greeter_img.classList.add("wave");
// })
    setTimeout(()=>{
        greeter_img.classList.remove("wave");
        greeter.classList.add("fade-out");
    },700);
    
})
greeter.addEventListener("animationend", ()=>{
    heading.classList.add("fade-in")
})