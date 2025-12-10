import syft as sy
from syft.service.dataset.dataset import CreateDataset, CreateAsset

print("🔐 Logging in as Data Owner…")
owner = sy.login(
    email="dataowner@clinic.org",
    password="dataownerpass",
    port=8080,
)
print("Logged in:", owner.logged_in_user)

#upload data using the dataset API (as per documentation)  load csv data from clinic_data.csv file  using pandas library  and convert it to pandas dataframe  and store it in df variable
with open("clinic_data.csv", "r") as f:
    csv_data = f.read()

#create dataset object using CreateDataset class
create_dataset = CreateDataset(name="clinic_glucose", description="Glucose dataset")

#create asset object using CreateAsset class
create_asset = CreateAsset(name="clinic_csv", data=csv_data, mock="glucose\n100\n200")

#add asset object to the dataset object using add_asset method
create_dataset.add_asset(create_asset)

#upload dataset object to the datasite using upload_dataset method
upload_result = owner.upload_dataset(create_dataset)
print("Upload result:", upload_result)