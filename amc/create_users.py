import syft as sy
from syft.service.user.user import ServiceRole

print("🔐 Logging in as Admin…")
admin = sy.login(
    email="info@openmined.org",
    password="changethis",
    port=8080,
)
print("Logged in:", admin.logged_in_user)

#create a user object using the user API (as per documentation)  by name "dataowner"
user = admin.users.create(name="dataowner", email="dataowner@clinic.org", password="dataownerpass", role=ServiceRole.DATA_OWNER)
print("User created:", user)

#create a user object using the user API (as per documentation)  by name "researcher"
user = admin.users.create(name="researcher", email="researcher@clinic.org", password="researcherpass", role=ServiceRole.DATA_SCIENTIST)
print("User created:", user)

