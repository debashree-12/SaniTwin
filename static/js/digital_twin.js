/* ==========================================================
DIGITAL TWIN DASHBOARD
PMEC BERHAMPUR
========================================================== */

Chart.defaults.font.family = "Segoe UI";

Chart.defaults.font.size = 14;

Chart.defaults.color = "#444";

Chart.defaults.plugins.legend.position = "bottom";

Chart.defaults.animation.duration = 1500;

/* ==========================================================
COLOR PALETTE
========================================================== */

const colors = {

    blue:"#0d6efd",

    green:"#198754",

    orange:"#fd7e14",

    red:"#dc3545",

    purple:"#6f42c1",

    cyan:"#20c997",

    yellow:"#ffc107",

    gray:"#6c757d"

};

/* ==========================================================
TWIN STATUS
========================================================== */

const statusCanvas = document.getElementById("statusChart");

if(statusCanvas){

new Chart(statusCanvas,{

type:"pie",

data:{

labels:statusLabels,

datasets:[{

data:statusValues,

backgroundColor:[

colors.green,

colors.orange,

colors.red

],

borderColor:"#ffffff",

borderWidth:3

}]

},

options:{

responsive:true,

plugins:{

title:{

display:true,

text:"Digital Twin Status"

}

}

}

});

}

/* ==========================================================
RISK DISTRIBUTION
========================================================== */

const riskCanvas=document.getElementById("riskChart");

if(riskCanvas){

const ctx=riskCanvas.getContext("2d");

const gradient=ctx.createLinearGradient(0,0,0,400);

gradient.addColorStop(0,"#ff6b6b");

gradient.addColorStop(1,"#ffd6d6");

new Chart(ctx,{

type:"bar",

data:{

labels:riskLabels,

datasets:[{

label:"Households",

data:riskValues,

backgroundColor:gradient,

borderRadius:8

}]

},

options:{

responsive:true,

plugins:{

title:{

display:true,

text:"Risk Distribution"

},

legend:{

display:false

}

},

scales:{

y:{

beginAtZero:true

}

}

}

});

}

/* ==========================================================
CLUSTER DISTRIBUTION
========================================================== */

const clusterCanvas=document.getElementById("clusterChart");

if(clusterCanvas){

new Chart(clusterCanvas,{

type:"bar",

data:{

labels:clusterLabels,

datasets:[{

label:"Average Risk",

data:clusterValues,

backgroundColor:colors.blue,

borderRadius:8

}]

},

options:{

responsive:true,

plugins:{

title:{

display:true,

text:"DBSCAN Cluster Distribution"

},

legend:{

display:false

}

},

scales:{

y:{

beginAtZero:true

}

}

}

});

}

/* ==========================================================
TOILET USAGE
========================================================== */

const toiletCanvas=document.getElementById("toiletChart");

if(toiletCanvas){

new Chart(toiletCanvas,{

type:"doughnut",

data:{

labels:toiletLabels,

datasets:[{

data:toiletValues,

backgroundColor:[

colors.green,

colors.orange,

colors.red,

colors.blue

]

}]

},

options:{

responsive:true,

cutout:"55%",

plugins:{

title:{

display:true,

text:"Toilet Usage"

}

}

}

});

}

/* ==========================================================
WATER AVAILABILITY
========================================================== */

const waterCanvas=document.getElementById("waterChart");

if(waterCanvas){

new Chart(waterCanvas,{

type:"bar",

data:{

labels:waterLabels,

datasets:[{

label:"Households",

data:waterValues,

backgroundColor:colors.cyan,

borderRadius:8

}]

},

options:{

responsive:true,

plugins:{

title:{

display:true,

text:"Water Availability"

},

legend:{

display:false

}

},

scales:{

y:{

beginAtZero:true

}

}

}

});

}

console.log("Digital Twin Dashboard Loaded Successfully");