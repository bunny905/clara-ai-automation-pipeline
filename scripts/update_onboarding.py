import os
import json

ONBOARD_FOLDER = "data/onboarding_calls"
ACCOUNTS_FOLDER = "outputs/accounts"
CHANGELOG_FOLDER = "changelog"


def extract_onboarding_updates(transcript):

    updates = {}

    if "business hours" in transcript.lower():
        updates["business_hours"] = "Updated from onboarding call"

    if "office address" in transcript.lower():
        updates["office_address"] = "Provided in onboarding call"

    if "emergency" in transcript.lower():
        updates["emergency_definition"] = ["Updated emergency rules"]

    return updates


def process_onboarding():

    files = os.listdir(ONBOARD_FOLDER)

    for i, file in enumerate(files):

        with open(os.path.join(ONBOARD_FOLDER, file)) as f:
            transcript = f.read()

        account_id = f"account_{i+1}"

        v1_path = os.path.join(ACCOUNTS_FOLDER, account_id, "v1", "memo.json")

        if not os.path.exists(v1_path):
            continue

        with open(v1_path) as f:
            memo = json.load(f)

        updates = extract_onboarding_updates(transcript)

        memo_v2 = memo.copy()
        memo_v2.update(updates)

        v2_folder = os.path.join(ACCOUNTS_FOLDER, account_id, "v2")
        os.makedirs(v2_folder, exist_ok=True)

        memo_v2_file = os.path.join(v2_folder, "memo.json")

        with open(memo_v2_file, "w") as f:
            json.dump(memo_v2, f, indent=4)

        # changelog
        os.makedirs(CHANGELOG_FOLDER, exist_ok=True)

        changelog_file = os.path.join(CHANGELOG_FOLDER, f"{account_id}_changes.txt")

        with open(changelog_file, "w") as f:
            f.write("Changes from v1 → v2\n\n")
            for key in updates:
                f.write(f"{key} updated from onboarding call\n")

        print(f"Updated {account_id} to v2")


if __name__ == "__main__":
    process_onboarding()