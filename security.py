import os
import sys

TARGET_FOLDER = "mock_deployment"

# Keywords that indicate a route handles sensitive data
SENSITIVE_KEYWORDS = ["admin", "finance", "user_profile", "payment", "dashboard"]

def check_file_protection(content: str, filename: str) -> list[str]:
    """Returns a list of reasons why a route file is unprotected."""
    reasons = []
    content_lower = content.lower()
    name_lower = filename.lower()

    has_auth_header = "authorization" in content_lower
    is_marked_private = 'visibility = "private"' in content_lower
    is_marked_public = 'visibility = "public"' in content_lower
    is_sensitive = any(
        keyword in content_lower or keyword in name_lower for keyword in SENSITIVE_KEYWORDS
    )
    # Check for missing authorization header
    if not has_auth_header and is_sensitive:
        reasons.append("Missing Authorization header for sensitive route.")

    # Check for incorrect visibility
    if is_sensitive and is_marked_public:
        reasons.append("Sensitive route marked as public instead of private.")
    elif not is_sensitive and is_marked_private:
        reasons.append("Non-sensitive route marked as private.")
    elif not is_sensitive and not is_marked_private and not is_marked_public:
        reasons.append("Non-sensitive route missing visibility declaration.")

    return reasons

def scan_deployment():
    if not os.path.exists(TARGET_FOLDER):
        print(f"Target folder '{TARGET_FOLDER}' does not exist.")
        sys.exit(1)

    py_files = sorted(
        f for f in os.listdir(TARGET_FOLDER) if f.endswith(".py")
    )
    if not py_files:
        print(f"No Python files found in '{TARGET_FOLDER}'.")
        sys.exit(1)

    unprotected_files = []
    protected_files = []

    print(f"Scanning '{TARGET_FOLDER}' for protected vs unprotected routes...\n")

    for filename in py_files:
        file_path = os.path.join(TARGET_FOLDER, filename)
        with open(file_path, "r") as f:
            content = f.read()

        reasons = check_file_protection(content, filename)
        if reasons:
            unprotected_files.append((filename, reasons))
        else:
            protected_files.append(filename)

    print("\n" + "-" * 45)
    print(f"Protected: {len(protected_files)}")
    print(f"Unprotected: {len(unprotected_files)}")
    if unprotected_files:
        print("\nBUILD FAILED: Unprotected routes detected.")
        sys.exit(1)
    else:
        print("\nBUILD SUCCESS: All routes are protected.")
        sys.exit()

if __name__ == "__main__":
    scan_deployment()