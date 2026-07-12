/* ==========================================================
BAYESIAN NETWORK DASHBOARD
Digital Twin Research Dashboard
PMEC Berhampur
========================================================== */

Chart.defaults.font.family = "Segoe UI";
Chart.defaults.font.size = 14;
Chart.defaults.color = "#2c3e50";

/* ==========================================================
COLOR PALETTE
========================================================== */

const colors = {
    blue: "#0d6efd",
    green: "#198754",
    orange: "#fd7e14",
    red: "#dc3545",
    purple: "#6f42c1",
    cyan: "#20c997",
    yellow: "#ffc107"
};

/* ==========================================================
RISK DISTRIBUTION (DOUGHNUT)
========================================================== */

const riskCanvas = document.getElementById("riskChart");

if (riskCanvas) {

    new Chart(riskCanvas, {

        type: "doughnut",

        data: {

            labels: riskLabels,

            datasets: [{

                data: riskValues,

                backgroundColor: [
                    colors.green,
                    colors.orange,
                    colors.red
                ],

                borderWidth: 3,
                borderColor: "#ffffff"

            }]

        },

        options: {

            responsive: true,

            maintainAspectRatio: false,

            cutout: "60%",

            plugins: {

                legend: {

                    position: "bottom"

                },

                title: {

                    display: true,

                    text: "Risk Class Distribution"

                }

            }

        }

    });

}

/* ==========================================================
CLUSTER RISK
========================================================== */

const clusterCanvas = document.getElementById("clusterChart");

if (clusterCanvas) {

    const ctx = clusterCanvas.getContext("2d");

    const gradient = ctx.createLinearGradient(0,0,0,400);

    gradient.addColorStop(0,"#0d6efd");
    gradient.addColorStop(1,"#6ea8fe");

    new Chart(ctx,{

        type:"bar",

        data:{

            labels:clusterLabels,

            datasets:[{

                label:"Average Risk",

                data:clusterValues,

                backgroundColor:gradient,

                borderRadius:8

            }]

        },

        options:{

            responsive:true,

            maintainAspectRatio:false,

            plugins:{

                legend:{display:false},

                title:{

                    display:true,

                    text:"Cluster-wise Risk Score"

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
SCENARIO ANALYSIS
========================================================== */

const scenarioCanvas = document.getElementById("scenarioChart");

if(scenarioCanvas){

    const ctx = scenarioCanvas.getContext("2d");

    const gradient = ctx.createLinearGradient(0,0,0,350);

    gradient.addColorStop(0,"rgba(13,110,253,.4)");
    gradient.addColorStop(1,"rgba(13,110,253,.05)");

    new Chart(ctx,{

        type:"line",

        data:{

            labels:scenarioLabels,

            datasets:[{

                label:"Adoption Probability",

                data:scenarioValues,

                borderColor:colors.blue,

                backgroundColor:gradient,

                fill:true,

                tension:.4,

                pointRadius:6,

                pointHoverRadius:8

            }]

        },

        options:{

            responsive:true,

            maintainAspectRatio:false,

            plugins:{

                title:{

                    display:true,

                    text:"Scenario Analysis"

                }

            },

            scales:{

                y:{

                    beginAtZero:true,

                    max:1,

                    ticks:{

                        callback:function(v){

                            return (v*100)+"%";

                        }

                    }

                }

            }

        }

    });

}

/* ==========================================================
HOUSEHOLD RISK (POLAR AREA)
========================================================== */

const householdCanvas = document.getElementById("householdChart");

if(householdCanvas){

    new Chart(householdCanvas,{

        type:"polarArea",

        data:{

            labels:riskLabels,

            datasets:[{

                data:riskValues,

                backgroundColor:[
                    colors.green,
                    colors.orange,
                    colors.red
                ]

            }]

        },

        options:{

            responsive:true,

            maintainAspectRatio:false,

            plugins:{

                title:{

                    display:true,

                    text:"Household Risk"

                }

            }

        }

    });

}

/* ==========================================================
MODEL OVERVIEW (RADAR)
========================================================== */

const networkCanvas = document.getElementById("networkChart");

if(networkCanvas){

    new Chart(networkCanvas,{

        type:"radar",

        data:{

            labels:[
                "Nodes",
                "Edges",
                "CPDs",
                "Accuracy",
                "Risk"
            ],

            datasets:[{

                label:"Bayesian Network",

                data:[
                    totalNodes,
                    totalEdges,
                    totalCPDs,
                    accuracy,
                    avgRisk
                ],

                borderColor:colors.blue,

                backgroundColor:"rgba(13,110,253,.25)",

                borderWidth:2

            }]

        },

        options:{

            responsive:true,

            maintainAspectRatio:false,

            scales:{

                r:{

                    beginAtZero:true

                }

            }

        }

    });

}

/* ==========================================================
ANIMATION
========================================================== */

window.addEventListener("load",()=>{

    document.querySelectorAll(".card").forEach((card,index)=>{

        card.style.opacity=0;

        card.style.transform="translateY(20px)";

        setTimeout(()=>{

            card.style.transition=".5s";

            card.style.opacity=1;

            card.style.transform="translateY(0px)";

        },index*120);

    });

});

console.log("Bayesian Dashboard Loaded Successfully");