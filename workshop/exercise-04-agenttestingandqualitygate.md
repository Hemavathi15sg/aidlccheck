# Exercise 04: Agent Testing and Quality Gate

>**Duration:** 10 min  
>**Objective:** Test the agent's functionality and ensure it meets quality standards <br>
>**Tech Showcase:** Agent invocation, tool calling, response validation

---

## Part 1: Test Agent Functionality

Create a new branch for this exercise to keep changes isolated from the main branch.

```bash
git switch -c feature/agent-testing-quality-gate
```

The agent from Exercise 03 needs to be tested for its functionality and quality. Use the following prompts to test the agent's functionality and ensure it meets the quality gate requirements.


```bash
Add unit tests for the agent’s data-loading functions using the bundled JSON files. Verify each returns the expected data and handles invalid JSON.
```
---

## Part 2: Test the Agent's Readiness Logic

### Step 1: Test the agent

Run the following command to test the agent's data-loading logic:

```bash
cd <agent-folder>/src/agent-framework-agent-basic-responses
.\.venv\Scripts\python.exe -m unittest discover -s tests -v
```

### Step 2: Commit Changes

Run the following commands to commit your changes:

```bash
git add .
git commit -m "Add structured release readiness report"
git push origin feature/release-readiness-report
```
---

### Step 3: Copilot Automated Code Review

Enable Copilot Automated Code Review for this repo.

Follow [Creating a branch protection rule](https://docs.github.com/en/repositories/configuring-branches-and-merges-in-your-repository/managing-protected-branches/managing-a-branch-protection-rule#creating-a-branch-protection-rule) with:

- Require pull requests to automatically request Copilot code review, if available.
- After all, keep the Enforcement status to **Active**, and click on **Create rule**.

or manually assign Copilot code review to pull requests.

---

## Part 3: Agent Deployment 

### Step 1: Deploy the agent to Azure

As a final step, deploy the agent to Azure using the following command:

```bash
azd ai agent deploy
```

**Checklist:**

- [ ] Structured release-readiness report implemented
- [ ] Tests for the readiness decision logic exist
- [ ] Agent runs successfully with test messages

---

## Next Step

Move to **Exercise 05: [Agent Evaluation](exercise-05-agentevaluation.md)**
