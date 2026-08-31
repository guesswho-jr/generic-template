const usr = document.getElementById("usr");
let email;
let punctuation = '!"#$%&\'()*+,/:;<=>?@[\\]^`{|}~ ';
const pwd = document.getElementById("pwd");
const errortext = document.createElement("p");
const form = document.querySelector("form");
errortext.style.fontSize="80%";
errortext.style.color="#e74a3b";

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
function check(){
    errortext.textContent="";
    for (let i of punctuation){
        if (usr.value.includes(i) || pwd.value.includes(i)){
            errortext.textContent="Your credentials contain invalid character(s)!!";
            document.querySelector(".msg").appendChild(errortext);
            return false;
        }
    }
    return true;
}
document.addEventListener("submit",e=>{
            e.preventDefault();
            if (usr.value == "" || pwd.value == ""){
            Swal.fire({
                title: "The form is incomplete",
                icon: "error",
            });
        }
        const formdata = new FormData(form);
            if (check()){
                e.preventDefault();
                $.ajax({
                    url: "",
                    type: "POST",
                    data: formdata,
                    cache: false,
                    processData: false,
                    contentType: false,
                    beforeSend: (xhr)=>{
                        xhr.setRequestHeader("X-CSRFToken",getCookie("csrftoken"));
                    },
                    success: response=>{
                        response = JSON.parse(response);
                        if (response.type == "ERROR"){
                        document.querySelector('.fancy_msg').classList.toggle("fade");
                        document.querySelector(".fancy_msg_content").textContent = response.content;
                        }
                        else if (response.type=="SUCCESS"){
                            window.location.href=`http://localhost:3000`;
                        }
                        
                    },
                    error: error=>{
                        alert("Error occured");
                        document.querySelector('.fancy_msg').classList.toggle("fade");
                        document.querySelector(".fancy_msg_content").textContent =`Error occured ${error.status}` ;
                    }
                })
            }
        });
////
