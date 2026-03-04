import os

print("Running Demo Pipeline...")
os.system("python3 scripts/extract_demo.py")

print("Generating Agent Specs...")
os.system("python3 scripts/generate_agent.py")

print("Processing Onboarding Updates...")
os.system("python3 scripts/update_onboarding.py")

print("Pipeline completed successfully.")