import os
import json

ACCOUNTS_FOLDER = "outputs/accounts"


def generate_diff():

    accounts = os.listdir(ACCOUNTS_FOLDER)

    for account in accounts:

        v1_file = os.path.join(ACCOUNTS_FOLDER, account, "v1", "memo.json")
        v2_file = os.path.join(ACCOUNTS_FOLDER, account, "v2", "memo.json")

        if not os.path.exists(v1_file) or not os.path.exists(v2_file):
            continue

        with open(v1_file) as f:
            v1 = json.load(f)

        with open(v2_file) as f:
            v2 = json.load(f)

        diff_lines = ["Changes from v1 → v2\n"]

        keys = set(v1.keys()).union(set(v2.keys()))

        for key in keys:
            if v1.get(key) != v2.get(key):
                diff_lines.append(f"{key}")
                diff_lines.append(f"v1: {v1.get(key)}")
                diff_lines.append(f"v2: {v2.get(key)}\n")

        diff_file = os.path.join(ACCOUNTS_FOLDER, account, "diff.txt")

        with open(diff_file, "w") as f:
            f.write("\n".join(diff_lines))

        print(f"Diff generated for {account}")


if __name__ == "__main__":
    generate_diff()