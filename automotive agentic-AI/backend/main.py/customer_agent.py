def contact_customer(vehicle_id, diagnosis):
    print(f"""
    📞 Voice Agent:
    Hello! We detected {diagnosis['issue']} in your vehicle.
    We recommend immediate servicing to avoid breakdown.
    """)
