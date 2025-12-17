def diagnose_issue(analysis):
    if analysis["engine_temp"] > 95 or analysis["vibration"] > 7:
        return {
            "risk": "HIGH",
            "issue": "Potential Engine Failure"
        }
    return {
        "risk": "LOW",
        "issue": "Normal"
    }
