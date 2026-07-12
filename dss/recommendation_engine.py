# ==========================================================
# SANITATION DIGITAL TWIN DSS
# RECOMMENDATION ENGINE
# ==========================================================

"""
This module generates intervention recommendations
for every household based on the assigned priority.

Input
-----
Priority Ranking Output

Output
------
Recommendation
Department Responsible
Expected Completion Time
Estimated Impact
"""

# ==========================================================
# FUNCTION
# ==========================================================

def generate_recommendations(households):

    """
    Generate intervention recommendation
    for every household.
    """

    recommendation_list = []

    for house in households:

        priority = house["Priority"]

        toilet = house["Toilet_Ownership"]

        usage = house["Toilet_Usage"]

        water = house["Water_Availability"]

        awareness = house["Awareness"]

        # -----------------------------------------
        # DEFAULT VALUES
        # -----------------------------------------

        recommendation = ""
        department = ""
        duration = ""
        impact = ""

        # -----------------------------------------
        # CRITICAL
        # -----------------------------------------

        if priority == "Critical":

            if toilet == 0:

                recommendation = (
                    "Construct household toilet immediately "
                    "under SBM Scheme."
                )

            elif usage == 0:

                recommendation = (
                    "Behaviour change campaign and "
                    "daily monitoring."
                )

            else:

                recommendation = (
                    "Immediate sanitation inspection."
                )

            department = "Panchayat + SBM Office"

            duration = "Within 7 Days"

            impact = "Very High"

        # -----------------------------------------
        # VERY HIGH
        # -----------------------------------------

        elif priority == "Very High":

            if water == 0:

                recommendation = (
                    "Provide water connection and "
                    "promote toilet usage."
                )

            else:

                recommendation = (
                    "Weekly sanitation awareness program."
                )

            department = "Panchayat"

            duration = "Within 15 Days"

            impact = "High"

        # -----------------------------------------
        # HIGH
        # -----------------------------------------

        elif priority == "High":

            recommendation = (
                "Conduct awareness campaign and "
                "household counselling."
            )

            department = "ASHA Worker"

            duration = "1 Month"

            impact = "Moderate"

        # -----------------------------------------
        # MEDIUM
        # -----------------------------------------

        elif priority == "Medium":

            recommendation = (
                "Monthly monitoring and hygiene education."
            )

            department = "Village Volunteer"

            duration = "2 Months"

            impact = "Medium"

        # -----------------------------------------
        # LOW
        # -----------------------------------------

        else:

            recommendation = (
                "Routine monitoring."
            )

            department = "Panchayat"

            duration = "Quarterly"

            impact = "Low"

        # -----------------------------------------
        # SAVE RESULT
        # -----------------------------------------

        house["Recommendation"] = recommendation

        house["ResponsibleDepartment"] = department

        house["CompletionTime"] = duration

        house["ExpectedImpact"] = impact

        recommendation_list.append(house)

    return recommendation_list