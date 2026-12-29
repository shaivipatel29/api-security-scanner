# Route: /admin/dashboard
# Role: admin
# Status: UNPROTECTED (sensitive route marked as public instead of private)

def get_admin_dashboard():
  # Missing Authorization header for admin access
  visibility = "public"  # This should be "private" to restrict access to admins only
  return{"message": "sensitive admin dashboard information", "status": 200}

