from agents.data_analysis_agent import analyze_vehicle
from agents.diagnosis_agent import diagnose_issue
from agents.customer_agent import contact_customer
from agents.scheduling_agent import schedule_service
from agents.manufacturing_agent import manufacturing_insights
from ueba.ueba_monitor import ueba_check

def master_agent(vehicle_id):
    ueba_check("MasterAgent", "start_workflow")

    analysis = analyze_vehicle(vehicle_id)
    diagnosis = diagnose_issue(analysis)

    if diagnosis["risk"] == "HIGH":
        contact_customer(vehicle_id, diagnosis)
        appointment = schedule_service(vehicle_id)
        insights = manufacturing_insights(diagnosis)

        return {
            "status": "Service Scheduled",
            "appointment": appointment,
            "manufacturing_feedback": insights
        }

    return {"status": "Vehicle Healthy"}
