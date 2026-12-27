def analyse_event(event):
    if event == "Normal Activity":
        return {
            "category": "NORMAL",
            "priority": "LOW",
            "message": "No unusual simulated event."
        }
    elif event == "Environmental Change":
        return {
            "category": "ENVIRONMENT",
            "priority": "MEDIUM",
            "message": "Environmental change recorded."
        }
    elif event == "Unusual Simulated Activity":
        return {
            "category": "REVIEW REQUIRED",
            "priority": "HIGH",
            "message": "Human verification required."
        }
    else:
        return {
            "category": "MAINTENANCE",
            "priority": "LOW",
            "message": "Equipment maintenance recorded."
        }