// =================================================
// PANCHAYAT DIGITAL TWIN DASHBOARD JS
// =================================================


// Risk Chart

new Chart(
document.getElementById(
"riskChart"
),
{

type:"doughnut",

data:{

labels:risk_labels,


datasets:[{

data:risk_values


}]

},

options:{

responsive:true

}

});




// Cluster Chart


new Chart(

document.getElementById(
"clusterChart"
),

{

type:"bar",


data:{

labels:cluster_labels,


datasets:[{

label:"Households",

data:cluster_values


}]

},


options:{

responsive:true

}

}

);




// KPI Animation


document
.querySelectorAll(".counter")
.forEach(
counter=>{


let value =
counter.innerHTML;


counter.innerHTML=0;


let i=0;


setInterval(()=>{


if(i<value){

i++;


counter.innerHTML=i;


}


},20);



});

// ---------------- DBSCAN ----------------

new Chart(document.getElementById("clusterChart"),{

type:"bar",

data:{

labels:cluster_labels,

datasets:[{

label:"Households",

data:cluster_values

}]

}

});

// ---------------- Bayesian ----------------

new Chart(document.getElementById("bayesianChart"),{

type:"pie",

data:{

labels:["High","Medium","Low"],

datasets:[{

data:bayesian_values

}]

}

});

// ---------------- System Dynamics ----------------

new Chart(document.getElementById("systemChart"),{

type:"line",

data:{

labels:future_labels,

datasets:[{

label:"Future Risk",

data:future_values,

fill:false

}]

}

});
