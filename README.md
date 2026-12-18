# RaviShop AI 2026

AI-driven DevOps platform: a Flask API with an AI agent (AWS Bedrock Mantle, `openai.gpt-oss-120b`) that debugs errors, checks logs, detects anomalies and suggests auto-healing, wrapped in a full CI/CD and DevSecOps pipeline.

## Related repositories

| Repo | Purpose |
|------|---------|
| ravishop-ai-app (this repo) | Flask API, AI agent, Dockerfile, CI/CD pipeline |
| ravishop-ai-infra | Terraform (VPC, EC2, RDS, IAM) and Ansible roles |
| ravishop-ai-k8s | Kubernetes manifests, Argo CD config, monitoring config |

## Tech stack

- **App:** Python 3.11, Flask, Prometheus client
- **AI:** AWS Bedrock Mantle (OpenAI SDK compatible)
- **Containers:** Docker, Docker Compose, AWS ECR
- **IaC:** Terraform, Ansible
- **CI/CD:** GitHub Actions
- **DevSecOps:** Gitleaks, flake8, Checkov, Trivy, Grype, SonarCloud
- **Monitoring:** Prometheus, Grafana, Node Exporter, CloudWatch
- **GitOps (config only):** Kubernetes manifests, Argo CD

## Architecture

```mermaid
flowchart LR
    Dev["Developer"] -->|push| GH["GitHub"]

    subgraph CI["CI/CD: GitHub Actions"]
        direction TB
        S1["Gitleaks"] --> S2["flake8"] --> S4["Docker build, Trivy, Grype"] --> S5["Push to ECR (optional)"]
        S1 --> S6["pytest"] --> S4
        S1 --> S3["Checkov"]
    end

    GH --> CI
    S5 -->|push image| ECR["AWS ECR"]

    subgraph IaC["Infrastructure as Code"]
        TF["Terraform: VPC, EC2, RDS, IAM"]
        AN["Ansible: Docker and app roles"]
        TF --> AN
    end

    AN -->|git clone and docker-compose build| EC2

    subgraph EC2["AWS EC2"]
        direction TB
        APP["Flask API container"]
        NE["Node Exporter"]
        HEAL["self_heal.sh via cron (deployed by Ansible)"]
        HEAL -.->|restart if down| APP
    end

    APP -->|AI requests| AI["AWS Bedrock Mantle"]

    subgraph MON["Monitoring"]
        direction TB
        PROM["Prometheus"] --> GRAF["Grafana"]
    end

    APP -->|/metrics| PROM
    NE --> PROM
    EC2 -.->|planned, agent config pending| CW["CloudWatch"]
```

## API endpoints

| Endpoint | Description |
|----------|-------------|
| `/health` | Health check |
| `/` | Service info |
| `/ask` | Ask the AI model |
| `/debug` | AI error debugging |
| `/infra/status` | Infrastructure status |
| `/deploy/advice` | Deployment advice |
| `/cost/optimize` | Cost optimization tips |
| `/security/scan` | Security scan summary |
| `/logs/check` | Log analysis |
| `/metrics` | Prometheus metrics |
| `/anomaly/detect` | Anomaly detection |
| `/anomaly/heal` | Auto-heal action |

## CI/CD pipeline

On every push and pull request to `main`, GitHub Actions runs:

1. **Gitleaks**: secret scan
2. **flake8**: lint (after Gitleaks)
3. **pytest**: unit tests (after Gitleaks)
4. **Checkov**: IaC scan, runs in parallel (soft fail)
5. **Docker build, Trivy, Grype**: image build and vulnerability scan (report only), runs after flake8 and pytest pass
6. **Push to ECR**: on `main` only, image tagged with the commit SHA. Optional: runs only when the repository variable `ENABLE_ECR_PUSH` is `true` (switched off now because the AWS account is closed)

## Run locally

```bash
git clone https://github.com/Ravisahu7079/ravishop-ai-app.git
cd ravishop-ai-app
python3 -m venv venv && source venv/bin/activate
pip install -r requirements.txt
python app.py
```

Create a `.env` file (never commit it):

```
DB_USER=<your-db-user>
DB_PASSWORD=<your-strong-password>
DB_NAME=<your-db-name>
```

Run with Docker Compose:

```bash
docker compose up -d
```

## Security notes

- Secrets live in `.env` / `terraform.tfvars`, which are gitignored.
- A hardcoded DB password was found in an earlier commit; it was removed from the code and from git history. It belonged to a practice database that has since been destroyed.

## Project status

All AWS resources from the live deployment have been destroyed to avoid cost. The infrastructure is fully reproducible from the `ravishop-ai-infra` repo.

Kubernetes and Argo CD manifests are provided as configuration only and were not deployed live.

## Screenshots

### CI/CD pipeline (GitHub Actions)


![CI/CD pipeline](docs/screenshots/ci-with-tests.png)



### AI agent (AWS Bedrock Mantle)


![Bedrock AI model](docs/screenshots/Bedrock%20AI%20model.png)



### API test (Postman)


![Postman](docs/screenshots/Postman.png)



### Monitoring: Grafana


![Grafana dashboard](docs/screenshots/grafana%20dashboard.png)



### Monitoring: Prometheus


![Prometheus](docs/screenshots/Prometheus.png)



### Infrastructure as Code: Terraform


![Terraform deploy](docs/screenshots/terraform%20deploy.png)




### AWS: ECR image and EC2 instance


![ECR image](docs/screenshots/ECR%20image.png)




![EC2 instance](docs/screenshots/aws%20ec2%20instance.png)


## Author

Ravi Sahu, [@Ravisahu7079](https://github.com/Ravisahu7079)
