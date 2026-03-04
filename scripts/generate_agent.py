import os
import json

BASE_FOLDER = "outputs/accounts"


def generate_agent_spec(memo):

    agent = {
        "agent_name": memo.get("company_name", "Service Agent"),
        "voice_style": "professional",

        "system_prompt": f"""
You are Clara, an AI voice assistant.

Business hours flow:
- greet caller
- ask purpose
- collect name and phone number
- transfer call
- if transfer fails, inform caller
- close politely

After hours flow:
- greet caller
- ask purpose
- confirm emergency
- if emergency collect name, number, address
- attempt transfer
- if transfer fails assure follow-up

Supported services: {memo.get("services_supported", [])}

Emergency triggers: {memo.get("emergency_definition", [])}
""",

        "version": "v1"
    }

    return agent


def process_accounts():

    accounts = os.listdir(BASE_FOLDER)
    print("Accounts found:", accounts)

    for account in accounts:

        memo_path = os.path.join(BASE_FOLDER, account, "v1", "memo.json")

        if not os.path.exists(memo_path):
            continue

        with open(memo_path) as f:
            memo = json.load(f)

        agent = generate_agent_spec(memo)

        agent_file = os.path.join(BASE_FOLDER, account, "v1", "agent_spec.json")

        with open(agent_file, "w") as f:
            json.dump(agent, f, indent=4)

        print("Agent created for", account)


if __name__ == "__main__":
    process_accounts()