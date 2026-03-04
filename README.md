# Clara AI Automation Pipeline

This project builds an automation pipeline that converts demo and onboarding call transcripts into structured AI voice agent configurations.

## Pipeline Overview

Demo Call → Extract Account Memo → Generate Agent Spec (v1)

Onboarding Call → Update Memo → Generate Version (v2) → Generate Changelog and Diff

## Folder Structure

data/
  demo_calls/
  onboarding_calls/

scripts/
  extract_demo.py
  generate_agent.py
  update_onboarding.py
  generate_diff.py

outputs/accounts/
  versioned agent configurations

changelog/
  version update logs

## Running the Pipeline

Run the full automation pipeline:

python3 run_pipeline.py

This will:

1. Process demo transcripts
2. Generate account memo (v1)
3. Generate AI agent configuration
4. Process onboarding transcripts
5. Update account memo to v2
6. Generate changelog and diff

## Output

The system generates:

- memo.json (v1 and v2)
- agent_spec.json
- changelog files
- diff viewer showing changes between versions
