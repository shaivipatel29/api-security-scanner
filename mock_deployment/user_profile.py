# Route: /user_profile
# Role: user
# Status: PROTECTED

def get_user_profile():
    header = {"Authorization": "Bearer valid_token"}  # Assuming a valid token is provided for user access
    visibility = "private"  # Correct visibility for user route
    return {"user": "John Doe", "email": "john.doe@example.com", "status": 200}