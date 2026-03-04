import os
import json

# Path to demo call transcripts
DEMO_FOLDER = "data/demo_calls"

# Output folder
OUTPUT_FOLDER = "outputs/accounts"

def extract_information(transcript):
    
    # Simple rule based extraction (no paid AI)
    
    data = {
        "company_name": "Unknown",
        "business_hours": "Unknown",
        "services_supported": [],
        "emergency_definition": [],
        "notes": transcript[:200]
    }

    if "sprinkler" in transcript.lower():
        data["services_supported"].append("sprinkler services")

    if "alarm" in transcript.lower():
        data["services_supported"].append("fire alarm services")

    if "emergency" in transcript.lower():
        data["emergency_definition"].append("customer mentioned emergency")

    return data


def process_demo_calls():

    files = os.listdir(DEMO_FOLDER)

    for i, file in enumerate(files):

        with open(os.path.join(DEMO_FOLDER, file), "r") as f:
            transcript = f.read()

        account_id = f"account_{i+1}"

        extracted = extract_information(transcript)

        account_folder = os.path.join(OUTPUT_FOLDER, account_id, "v1")
        os.makedirs(account_folder, exist_ok=True)

        output_file = os.path.join(account_folder, "memo.json")

        with open(output_file, "w") as f:
            json.dump(extracted, f, indent=4)

        print(f"Created memo for {account_id}")


if __name__ == "__main__":
    process_demo_calls()