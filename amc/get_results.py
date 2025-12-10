import syft as sy

print("🔬 Logging in as Researcher…")
client = sy.login(
    email="researcher@clinic.org",
    password="researcherpass",
    port=8080,
)
print("Logged in:", client.logged_in_user)

#get all approved code requests (as per documentation)  using get_all_approved method  and store it in approved variable
approved = client.requests.get_all_approved()
print(f"Found {len(approved) if approved else 0} approved request(s)")

#get the dataset and asset (as per documentation)  using get_dataset and get_asset method and store it in dataset and asset variable
dataset = None
for ds in client.datasets:
    if ds.name == "clinic_glucose":
        dataset = ds
        break
if not dataset:
    raise ValueError("Dataset 'clinic_glucose' not found")
print("Found dataset:", dataset)

#get the asset object from the dataset object using the asset API (as per documentation)  by name "clinic_csv"
asset = None
for asset in dataset.assets:
    if asset.name == "clinic_csv":
        asset = asset
        break
if not asset:
    raise ValueError("Asset 'clinic_csv' not found")
print("Found asset:", asset)


#execute the approved code request (as per documentation)  use client.code.compute_mean method and store it in result_ao variable
result_ao = client.code.compute_mean(df=asset)
result = result_ao.get()
print(f"Result: {result}")