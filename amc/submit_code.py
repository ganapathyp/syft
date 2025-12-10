import syft as sy
import pandas as pd
from io import StringIO

print("🔐 Logging in as Researcher…")
client = sy.login(
    email="researcher@clinic.org",
    password="researcherpass",
    port=8080,
)
print("Logged in:", client.logged_in_user)

#get the dataset object from the datasite using the dataset API (as per documentation)  by name "clinic_glucose"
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

#create a function to compute the mean of the asset object using the asset API (as per documentation)  by name "clinic_csv" pandas library to compute the mean of the asset object  
def compute_mean(df):
    import pandas as pd
    from io import StringIO
    if isinstance(df, str):
        df = pd.read_csv(StringIO(df))
    else:
        df = df
    return df.mean()

#create a remote code object using the remote code API (as per documentation)  by name "clinic_csv"
remote_code = sy.syft_function_single_use(df=asset)(compute_mean)
print("Remote code:", remote_code)

#create a project object using the project API (as per documentation)  by name "clinic_glucose"
project = None
for proj in client.projects:
    if proj.name == "clinic_glucose":
        project = proj
        break
#if project does not exist, create it using the project API (as per documentation)  by name "clinic_glucose"
if not project:
    project = client.create_project(
        name="clinic_glucose",
        description="clinic_glucose project",
        user_email_address="researcher@clinic.org"
    )
    print("Project created:", project.name)
    
if not project:
    raise ValueError("Project 'clinic_glucose' not found")
print("Found project:", project)

#create a code request object using the code request API (as per documentation)  by name "clinic_glucose"
code_request = project.create_code_request(remote_code, client)
print("Code request submitted:", code_request)

#check code requests for status
code_requests = client.requests
for request in code_requests:
    print("Request status:", request.status)
