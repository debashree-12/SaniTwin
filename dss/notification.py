# ==========================================================
# NOTIFICATION SYSTEM
# ==========================================================


def generate_notifications(alerts):

    notifications = []

    for alert in alerts:

        if alert["Alert_Level"] == "Critical":

            receiver = "Panchayat + Health Officer"

        elif alert["Alert_Level"] == "High":

            receiver = "Village Coordinator"

        elif alert["Alert_Level"] == "Medium":

            receiver = "ASHA Worker"

        else:

            receiver = "Household"

        notifications.append({

            "Twin_ID": alert["Twin_ID"],

            "Receiver": receiver,

            "Notification": alert["Message"]

        })

    return notifications