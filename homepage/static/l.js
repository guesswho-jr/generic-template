let animation = anime.timeline({
    targets: document.getElementById("arrowdown"),
    translateY: 20,
    easing: "easeInOutQuad",
    duration: 1000,
    loop: true,
    direction: "alternate"
}).add({
    targets: document.getElementById("arrowdown"),
    fill: '#fff',
},0);
