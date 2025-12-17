ALLOWED_ACTIONS = {
    "MasterAgent": ["start_workflow"],
    "SchedulingAgent": ["schedule"]
}

def ueba_check(agent, action):
    if action not in ALLOWED_ACTIONS.get(agent, []):
        print(f"🚨 UEBA ALERT: {agent} attempted unauthorized action!")
