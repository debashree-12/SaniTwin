# ==========================================================
# SANITATION DIGITAL TWIN DSS
# PRIORITY RANKING MODULE
# ==========================================================

"""
This module assigns intervention priority
to every household.

Priority Levels

Critical
Very High
High
Medium
Low

The ranking is based on

1. Risk Score
2. Future Risk
3. Twin Health
4. Cluster Hotspot
5. Toilet Ownership
6. Toilet Usage
7. Water Availability
"""

# ==========================================================
# FUNCTION
# ==========================================================

def assign_priority(households):

    """
    Input
    -----
    households : list of dictionaries

    Output
    ------
    Updated household list
    """

    updated_households = []

    for house in households:

        risk = house["RiskScore"]

        future = house["FutureRisk"]

        health = house["TwinHealth"]

        cluster = house["Cluster_ID"]

        toilet = house["Toilet_Ownership"]

        usage = house["Toilet_Usage"]

        water = house["Water_Availability"]

        # ------------------------------------------
        # Priority Score
        # ------------------------------------------

        priority_score = 0

        # Risk Score

        priority_score += risk * 0.45

        # Future Risk

        priority_score += future * 0.20

        # Poor Health

        priority_score += (100-health) * 0.20

        # Hotspot Cluster

        if cluster != -1:

            priority_score += 5

        # Toilet Ownership

        if toilet == 0:

            priority_score += 10

        # Toilet Usage

        if usage == 0:

            priority_score += 10

        # Water Availability

        if water == 0:

            priority_score += 5

        # ------------------------------------------
        # Assign Priority
        # ------------------------------------------

        if priority_score >= 85:

            priority = "Critical"

        elif priority_score >= 70:

            priority = "Very High"

        elif priority_score >= 55:

            priority = "High"

        elif priority_score >= 35:

            priority = "Medium"

        else:

            priority = "Low"

        house["PriorityScore"] = round(priority_score,2)

        house["Priority"] = priority

        updated_households.append(house)

    return updated_households