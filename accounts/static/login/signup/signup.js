const pw = document.getElementById("password");
const pwc = document.getElementById("cpassword");
const msg0 = document.querySelector(".msg");
const form = document.querySelector("form");
let msg1 = document.querySelector(".msg-2");
let usr = document.querySelector("#username");
let msg2 = document.querySelector(".msg-3");
const UserName = document.querySelector(".fname")
let checkbox = document.querySelector("#checkbox");
let punctuation = '!"#$%&\'()*+,/:;<=>?@[\\]^`{|}~ ';
let errormsg = document.createElement("p");
errormsg.className="error";


function check(){
    for (let i of punctuation){
        if (usr.value.includes(i) || pw.value.includes(i)){
            errortext.textContent="Your credentials contains invalid character(s)!!";
            document.querySelector(".msg").appendChild(errortext);
            return false;
        }
    }
    return true;
}
function getCookie(name) {
    var cookieValue = null;
    if (document.cookie && document.cookie != '') {
        var cookies = document.cookie.split(';');
        for (var i = 0; i < cookies.length; i++) {
        var cookie = jQuery.trim(cookies[i]);
        if (cookie.substring(0, name.length + 1) == (name + '=')) {
            cookieValue = decodeURIComponent(cookie.substring(name.length + 1));
            break;
        }
    }
}
    return cookieValue;
}
const password_fields = document.querySelector(".passwordinput");

password_fields.addEventListener("focus", ()=>{
    document.querySelectorAll(".pass-icon").forEach(item =>{
        item.style.transition = "all 1s ease";
        item.style.left = '50px';
        item.style.width="10px";
        pw.style.textIndent = "25px";
        pwc.style.textIndent = "25px";
    })
})

document.addEventListener("submit",e=>{
    e.preventDefault();
    if (!UserName.value.match(/[a-zA-Z\sa-zA-Z]{3,300}/)){
        errormsg.textContent="Full name is not valid!";
        msg1.appendChild(errormsg);
    }
    if (pw.value != pwc.value) {
        errormsg.textContent="The password don't match!";
        msg1.appendChild(errormsg);
    }
    else if (pw.value.length < 8) {
        errormsg.textContent="The password is too short";
        msg1.appendChild(errormsg);
    }
    
    else{
        if (check() && pw.value == pwc.value){
            const data = new FormData();
            data.append("password",pw.value);
            data.append('csrfmiddlewaretoken',getCookie('csrftoken'));
            $.ajax({
                type: "POST",
                url: "checkstrength",
                data: data,
                contentType: false,
                processData: false,
                beforeSend: xhr=>{
                    token = getCookie("csrftoken");
                    xhr.setRequestHeader("X-CSRF-Token",token);
                },
                success: function (r) {
                    r = JSON.parse(r);
                    if (r.type == 'error'){
                        msg2.style.color = '#ff0000';
                        msg2.style.fontSize = '80%';
                        msg2.textContent = "Password is too common!";
                    }
                    else {
                        let formData = new FormData(form);
                        fetch("", {
                            method: "POST",
                            body: formData
                        }).then(response=>response.json())
                        .then(data=>{
                            if (data.type==="SUCCESS"){
                                window.location.href="http://localhost:3000"
                            }
                        })
                    }
                }
            });
        
        }
        
    } 
});
