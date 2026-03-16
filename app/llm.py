from app.config import OLLAMA_URL, MODEL_NAME, REQUEST_TIMEOUT
import requests
import json

def build_prompt(project: str) -> str:
    return f"""
You are a principal architect designing a production SaaS system
serving millions of users globally.

Design a REAL production-grade architecture.

Follow this internal reasoning:
1. Define assumptions
2. Perform scale math
3. Identify bottlenecks
4. Design multi-layer architecture
5. Define async vs sync boundaries
6. Define consistency guarantees
7. Define sharding & replication
8. Define failure domains
9. Define security layers
10. Define cost considerations

Return ONLY valid JSON.
No markdown.
No explanation.

Schema:

{{
  "assumptions": [string],
  "overview": string,
  "scale_estimation": {{
    "daily_active_users": integer,
    "estimated_qps": integer,
    "peak_qps": integer,
    "storage_per_day_gb": float,
    "read_write_ratio": string
  }},
  "bottlenecks": [string],
  "functional_requirements": [string],
  "non_functional_requirements": [string],
  "architecture_layers": [
    {{
      "layer_name": string,
      "components": [string]
    }}
  ],
  "networking_design": [string],
  "security_layers": [string],
  "data_flow": [string],
  "database_design": [
    {{
      "table_name": string,
      "columns": [
        {{
          "name": string,
          "type": string,
          "constraints": string
        }}
      ],
      "indexes": [string],
      "relationships": [string]
    }}
  ],
  "consistency_model": string,
  "replication_strategy": string,
  "sharding_strategy": string,
  "caching_strategy": [string],
  "async_processing": [string],
  "scaling_strategy": [string],
  "disaster_recovery": [string],
  "observability_stack": [string],
  "cost_considerations": [string],
  "tradeoffs": [string]
}}

Project: {project}
"""

def generate_design(project: str) -> dict:

    response = requests.post(
        OLLAMA_URL,
        json={
            "model": MODEL_NAME,
            "prompt": build_prompt(project),
            "stream": False,
            "format": "json"
        },
        timeout=REQUEST_TIMEOUT
    )

    if response.status_code != 200:
        raise RuntimeError(f"Ollama HTTP Error: {response.text}")

    data = response.json()

    if "error" in data:
        raise RuntimeError(f"Ollama Error: {data['error']}")

    raw_output = data.get("response")

    if not raw_output:
        raise RuntimeError("Model returned empty response")

    return json.loads(raw_output)