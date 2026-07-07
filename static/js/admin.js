// --------------------
// Theme Toggle
// --------------------

const body = document.body;

const btn = document.getElementById("themeToggle");

if(localStorage.getItem("theme") === "dark"){

    body.classList.remove("light-mode");

    body.classList.add("dark-mode");

    btn.innerHTML = "☀️";

}

btn.onclick = function(){

    body.classList.toggle("dark-mode");

    body.classList.toggle("light-mode");

    if(body.classList.contains("dark-mode")){

        btn.innerHTML="☀️";

        localStorage.setItem("theme","dark");

    }

    else{

        btn.innerHTML="🌙";

        localStorage.setItem("theme","light");

    }

};

// --------------------
// Reports Chart
// --------------------

new Chart(

document.getElementById("reportsChart"),

{

type:"bar",

data:{

labels:["Mon","Tue","Wed","Thu","Fri"],

datasets:[{

label:"Reports",

data:[4,7,5,9,6]

}]

}

});

// --------------------
// Downloads Chart
// --------------------

new Chart(

document.getElementById("downloadsChart"),

{

type:"doughnut",

data:{

labels:["JSON","Markdown"],

datasets:[{

data:[8,5]

}]

}

});