# Exercise 05: Agent Evaluation

>**Duration:** 10 min  
>**Objective:** Evaluate the agent's functionality and performance <br>
>**Tech Showcase:** GitHub Actions, Foundry evaluation suite

---
## Part 1: Generate Agent Evaluation with Foundry

### Step 1: Generate Evaluation Suite 

In foundry tool kit, select *Developer Tools* -> *Monitor* and then choose *Evaluation* to generate a new evaluation suite for the agent.

### Step 2: Configure Evaluation Suite  

Configure the evaluation suite by selecting parameters like Intent resolution, Tool call, relevance, fluency and F1 score.

Select the suitable model and you can import existing evaluation cases or use sample cases provided by the tool.

## Part 2: Automated Agent Evaluation using GitHub Actions

### Step 1: Create application in Microsoft Entra ID, and generate federated credentials for the application.

To Create an application in Microsoft Entra ID and generate federated credentials for the application, follow these steps:

  - Go to Microsoft Entra ID.
  - Select Manage > App registrations.
  - Select New registration.
  - Add a name, choose Single tenant, and click Register.
  - Copy the required IDs such as the Directory (tenant) ID and Application (client) ID.
  - Open the app and select Certificates & secrets.
  - Add a federated credential to allow GitHub Actions to authenticate securely.
  - Configure GitHub Actions to deploy Azure resources using the federated credential.
  - Refer [documentation](https://docs.github.com/en/rest/orgs/orgs?apiVersion=2026-03-10#get-an-organization) to know how to get organization ID and repository ID for the GitHub repository.
  - You can use the following command to get the organization ID and repository ID for the GitHub repository:

  ```bash
    curl -H "Accept: application/vnd.github+json" \
    https://api.github.com/orgs/{org}
    curl -H "Accept: application/vnd.github+json" \
    https://api.github.com/repos/{org}/{repo}
    
  ```
  - Select Entity type as `Pull request`
  - Give the federated credential a name and save it. 
  - Go to Overview and copy the Application (client) ID and Directory (tenant) ID for later use.

### Step 2: Create github action using prompt

Use the following prompt to create a GitHub action workflow for agent evaluation with microsoft/ai-agent-evaluation. 
Refer to [microsoft/ai-agent-evaluation](https://learn.microsoft.com/en-us/azure/foundry/how-to/evaluation-github-action) for more information.

```
Create .github/workflows/agent-evaluation.yml to automate the agent evaluation. Trigger it on pull requests, pushes to the repository's default branch, and manual runs. Authenticate using azure/login@v2 with GitHub OIDC and repository variables. Use microsoft/ai-agent-evals@v3-beta with my Foundry project endpoint, evaluation deployment, and agent ID, and set data-path to ${{ github.workspace }}/evals/contoso-shop-agent-evaluation.json.
```

### Step 3: Add the following secrets to your GitHub repository

Go to your GitHub repository, select Settings > Secrets and variables > Actions > New repository secret. Add the following secrets:

| Secret Name | Value |
|-------------|-------|
| AZURE_CLIENT_ID | Application (client) ID from Microsoft Entra ID |
| AZURE_TENANT_ID | Directory (tenant) ID from Microsoft Entra ID |
| AZURE_SUBSCRIPTION_ID | Subscription ID from Azure portal |
| AZURE_AI_PROJECT_ENDPOINT | Foundry project endpoint |
| AZURE_AI_EVALUATION_DEPLOYMENT | Evaluation deployment name |
| AZURE_AI_AGENT_ID | Agent ID |

### Step 4: Trigger the GitHub Action workflow

Run the GitHub Action workflow to evaluate the agent. View the results in the Actions tab.


---

**Checklist:**

- [ ] Create an evaluation suite in Foundry Toolkit for the agent.
- [ ] Create a GitHub action workflow to automate the agent evaluation using microsoft/ai-agent-evaluation.
- [ ] Add the required secrets to your GitHub repository for authentication and configuration.

---

## Next Step

Move to **Exercise 06: [Agent UI](exercise-06-web-ui-optional.md)**
  