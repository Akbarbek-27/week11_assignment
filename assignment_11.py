def book_session(members_db, schedule_db, member_id, class_name, spots):
    if member_id not in members_db:
        raise KeyError("Member ID not found")
    if class_name not in schedule_db:
        raise KeyError("Class not found")
    try:
        spots = int(spots)
    except ValueError:
        raise ValueError("Spots must be positive integer")
    if spots < 1:
        raise ValueError("Spots must be positive integer")
    credits = schedule_db[class_name]['cost']
    pass_type = members_db[member_id]['pass_type']
    member_balance = members_db[member_id]["credits"]
    if pass_type == "Premium":
        total_credits = 0
    else:
        total_credits = spots * credits
    if member_balance < total_credits:
        raise ValueError("Insufficient credits")
    members_db[member_id]["credits"] -= total_credits
    return total_credits
def process_gym_bookings(members_db, schedule_db, booking_queue):
    credits_used = 0
    declined_bookings = 0
    for booking in booking_queue:
        member_id, class_name, spots = booking
        try:
            result = book_session(members_db,schedule_db,member_id,class_name,spots)
            credits_used += result
        except (ValueError, KeyError) as e:
            print(f"Booking Error for {member_id}: {e}")
            declined_bookings += 1
    return {'credits_used': credits_used, 'declined_bookings': declined_bookings}
schedule = {
    "Yoga":   {"cost": 5},
    "Boxing": {"cost": 10}
}

# Format: {ID: {"credits": int, "pass_type": str}}
members = {
    "M1": {"credits": 20, "pass_type": "Standard"},
    "M2": {"credits": 5,  "pass_type": "Premium"} # Free classes
}

queue = [
    ("M1", "Yoga", 2),      # Valid. Cost: 10. Rem: 10.
    ("M2", "Boxing", 10),   # Valid. Cost: 0 (Premium). Rem: 5.
    ("M1", "Boxing", 2),    # Error: Cost 20 > 10.
    ("M9", "Zumba", 1),     # Error: Member ID not found.
    ("M1", "Pilates", 1),   # Error: Class not found.
    ("M2", "Yoga", 0)       # Error: Spots must be positive integer.
]
print(process_gym_bookings(members,schedule,queue))