import syft as sy

print("🔐 Logging in as Data Owner…")
owner = sy.login(
    email="dataowner@clinic.org",
    password="dataownerpass",
    port=8080,
)
print("Logged in:", owner.logged_in_user)

#get all pending code requests (as per documentation)  using get_all_pending method  and store it in pending variable
pending = owner.requests.get_all_pending()
print(f"Found {len(pending) if pending else 0} pending request(s)")

#approve the first pending code request (as per documentation)  using approve method
req = pending[0]
print(f"Approving request: {req.id}")
req.approve()
print("✓ Approved!")
