import os
import requests
import json

def generate_pipeline():
    # Path to the .env file in day5
    env_path = "/Users/as-mac-1224/Documents/genai/data_pipeline/gen_ai/day5/.env"
    api_key = None
    
    if os.path.exists(env_path):
        with open(env_path, "r") as f:
            for line in f:
                if line.startswith("GROQ_API_KEY="):
                    api_key = line.split("=")[1].strip()
                    break
    
    if not api_key:
        print("Error: GROQ_API_KEY not found in .env file.")
        return

    url = "https://api.groq.com/openai/v1/chat/completions"
    headers = {
        "Authorization": f"Bearer {api_key}",
        "Content-Type": "application/json"
    }
    
    prompt = """
    You are a Senior DevOps Engineer. Generate a production-quality `azure-pipelines.yml` for a Manufacturing IoT Python ETL project. 
    The pipeline must include:
    - Trigger: main branch
    - Stages:
        1. Build_and_Test: Python 3.11, install requirements, run pytest with coverage. Use caching for pip.
        2. Docker_Build_and_Push: Build the image using the existing Dockerfile, tag with BuildId, and push to Azure Container Registry (ACR).
        3. Deploy_to_AKS: Deploy the image to an Azure Kubernetes Service (AKS) cluster using 'kubectl apply'.
    - Use variable groups named 'iot-pipeline-vars'.
    - Ensure clear stage and job names.
    - Output ONLY the valid YAML code. Do not include markdown formatting or explanations.
    """
    
    data = {
        "model": "llama-3.1-8b-instant",
        "messages": [
            {"role": "system", "content": "You are a helpful assistant that outputs only YAML code."},
            {"role": "user", "content": prompt}
        ],
        "temperature": 0.2
    }
    
    try:
        response = requests.post(url, headers=headers, data=json.dumps(data))
        response.raise_for_status()
        result = response.json()
        yaml_content = result['choices'][0]['message']['content'].strip()
        
        # Clean up output
        if "```" in yaml_content:
            yaml_content = yaml_content.split("```")[1]
            if yaml_content.startswith("yaml"):
                yaml_content = yaml_content[4:]
            
        with open("azure-pipelines.yml", "w") as f:
            f.write(yaml_content.strip())
        print("Successfully generated azure-pipelines.yml")
        
    except Exception as e:
        print(f"Failed to generate pipeline: {e}")

if __name__ == "__main__":
    generate_pipeline()
