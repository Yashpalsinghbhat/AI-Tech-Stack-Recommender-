import os
import pandas as pd

# Define the file path for the raw skills CSV
DATA_FILE = os.path.join(os.path.dirname(os.path.abspath(__file__)), "raw_skills.csv")

# Simulated dataset representing roles and their typical skill profile
SIMULATED_DATA = [
    {
        "role": "Data Scientist",
        "skills": "python, machine learning, deep learning, statistics, pandas, numpy, sql, scikit-learn, tensorflow, keras, data visualization, r, data cleaning, jupyter notebooks"
    },
    {
        "role": "DevOps Engineer",
        "skills": "docker, kubernetes, aws, terraform, ci/cd, git, linux, bash, ansible, jenkins, prometheus, grafana, cloud computing, scripting, shell"
    },
    {
        "role": "Backend Developer",
        "skills": "python, django, fastapi, databases, sql, postgresql, rest api, docker, redis, git, nodejs, go, java, spring boot, microservices, mongodb, system design, authentication"
    },
    {
        "role": "Frontend Developer",
        "skills": "html, css, javascript, typescript, react, vue, angular, tailwindcss, webpack, git, npm, frontend, sass, next.js, responsive design, dom manipulation"
    },
    {
        "role": "Cyber Security Analyst",
        "skills": "penetration testing, cryptography, network security, wireshark, firewall, linux, vulnerability assessment, threat intelligence, metasploit, owasp, incident response, security auditing"
    },
    {
        "role": "Cloud Architect",
        "skills": "aws, azure, gcp, cloud architecture, serverless, microservices, terraform, networking, security, kubernetes, load balancing, system design, disaster recovery"
    }
]

def generate_simulated_csv():
    """
    Generates the 'raw_skills.csv' file if it does not already exist
    in the application directory.
    """
    if not os.path.exists(DATA_FILE):
        df = pd.DataFrame(SIMULATED_DATA)
        df.to_csv(DATA_FILE, index=False)
        print(f"[INFO] Generated simulated 'raw_skills.csv' at: {DATA_FILE}")

def load_role_data() -> pd.DataFrame:
    """
    Loads the technical roles and their associated skills.
    Triggers CSV generation if the dataset does not exist.
    
    Returns:
        pd.DataFrame: DataFrame containing 'role' and 'skills' columns.
    """
    generate_simulated_csv()
    return pd.read_csv(DATA_FILE)

if __name__ == "__main__":
    # If run directly, generate the CSV and display it
    print("Initializing Data Provider...")
    df = load_role_data()
    print("\nSimulated Dataset loaded successfully:")
    print(df.to_string())
