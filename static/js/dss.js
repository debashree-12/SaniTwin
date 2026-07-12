/* ==========================================================
   SANITATION DIGITAL TWIN
   DECISION SUPPORT SYSTEM
   Dashboard Charts
========================================================== */

document.addEventListener("DOMContentLoaded", function () {

    /* ======================================================
       Priority Distribution
    ====================================================== */

    const priorityCanvas = document.getElementById("priorityChart");

    if (priorityCanvas) {

        new Chart(priorityCanvas, {

            type: "bar",

            data: {

                labels: priority_labels,

                datasets: [{

                    label: "Households",

                    data: priority_values,

                    backgroundColor: "#dc3545",

                    borderRadius: 6

                }]

            },

            options: {

                responsive: true,

                maintainAspectRatio: false,

                plugins: {

                legend: {

                display: false

            }

        }

    }

        });

    }


    /* ======================================================
       Risk Distribution
    ====================================================== */

    const riskCanvas = document.getElementById("riskChart");

    if (riskCanvas) {

        new Chart(riskCanvas, {

            type: "pie",

            data: {

                labels: risk_labels,

                datasets: [{

                    data: risk_values,

                    backgroundColor: [

                        "#28a745",

                        "#ffc107",

                        "#dc3545"

                    ]

                }]

            },

            options: {

    responsive: true,

    maintainAspectRatio: false

}

        });

    }


    /* ======================================================
       Recommendation Distribution
    ====================================================== */

    const recommendationCanvas = document.getElementById("recommendationChart");

    if (recommendationCanvas) {

        new Chart(recommendationCanvas, {

            type: "doughnut",

            data: {

                labels: recommendation_labels,

                datasets: [{

                    data: recommendation_values,

                    backgroundColor: [

                        "#0d6efd",

                        "#20c997",

                        "#ffc107",

                        "#dc3545"

                    ]

                }]

            },

            options: {

    responsive: true,

    maintainAspectRatio: false

}
        });

    }


    /* ======================================================
       Intervention Distribution
    ====================================================== */

    const interventionCanvas = document.getElementById("interventionChart");

    if (interventionCanvas) {

        new Chart(interventionCanvas, {

            type: "bar",

            data: {

                labels: intervention_labels,

                datasets: [{

                    label: "Interventions",

                    data: intervention_values,

                    backgroundColor: "#fd7e14",

                    borderRadius: 6

                }]

            },

            options: {

    responsive: true,

    maintainAspectRatio: false,

    plugins: {

        legend: {

            display: false

        }

    }

}

        });

    }


    /* ======================================================
       Scenario Analysis
    ====================================================== */

    const scenarioCanvas = document.getElementById("scenarioChart");

    if (scenarioCanvas) {

        new Chart(scenarioCanvas, {

            type: "line",

            data: {

                labels: scenario_labels,

                datasets: [{

                    label: "Average Risk",

                    data: scenario_values,

                    borderColor: "#17a2b8",

                    backgroundColor: "rgba(23,162,184,0.15)",

                    fill: true,

                    tension: 0.35

                }]

            },

            options: {

    responsive: true,

    maintainAspectRatio: false

}

        });

    }


    /* ======================================================
       Cost Benefit Analysis
    ====================================================== */

    const costCanvas = document.getElementById("costChart");

    if (costCanvas) {

        new Chart(costCanvas, {

            type: "bar",

            data: {

                labels: cost_labels,

                datasets: [

                    {

                        label: "Benefit",

                        data: benefit_values,

                        backgroundColor: "#28a745"

                    },

                    {

                        label: "Cost",

                        data: cost_values,

                        backgroundColor: "#dc3545"

                    }

                ]

            },

            options: {

    responsive: true,

    maintainAspectRatio: false

}
        });

    }

});