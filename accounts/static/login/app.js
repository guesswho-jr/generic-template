var links = document.querySelectorAll("form a");

        var el;
for (const i of links) {
    if (i.textContent=="Forgot password?"){
    el = i;
    }
};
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
$(el).click(function (e) { 
    e.preventDefault();
    
    Swal.fire({
        title: "Enter your email",
        text: "we will provide you with a link to reset your password",
        input: "email",
        showCancelButton: true,
        confirmButtonText: "Get me my code!",
        showLoaderOnConfirm: true,
        inputAttributes:{
            autocapitalize: 'off'
        },
        preConfirm: (login)=>{
        var data = new FormData(document.querySelector("form"));
        data.append("email",login);
        data.delete("username");
        data.delete("password");
            $.ajax({
                url:'reset',
                type:"POST",
                data: data,
                cache: false,
                processData: false,
                contentType: false,
                beforeSend: (xhr)=>{
                    xhr.setRequestHeader("X-CSRFToken",getCookie("csrftoken"))
                },
                success:response=>{
                    return JSON.stringify(response);
                }
            });
        },
    });
});