# Copyright (c) Microsoft. All rights reserved.

import json
import os
from pathlib import Path
from typing import Any

from agent_framework import Agent, tool
from agent_framework.foundry import FoundryChatClient
from agent_framework_foundry_hosting import ResponsesHostServer
from azure.identity import DefaultAzureCredential
from dotenv import load_dotenv

# Load environment variables from .env file
load_dotenv()

DATA_DIR = Path(__file__).parent / "data"


def _read_data_file(filename: str) -> dict[str, Any]:
    with (DATA_DIR / filename).open(encoding="utf-8") as data_file:
        return json.load(data_file)


@tool
def get_application_status() -> dict[str, Any]:
    """Retrieve the application status and development progress."""
    return _read_data_file("application_status.json")


@tool
def get_build_status() -> dict[str, Any]:
    """Retrieve the latest and previous build details and test results."""
    return _read_data_file("build_status.json")


@tool
def get_open_issues() -> dict[str, Any]:
    """Retrieve details for all currently open issues."""
    data = _read_data_file("open_issues.json")
    data["issues"] = [issue for issue in data["issues"] if issue["status"].casefold() == "open"]
    return data


def main():
    model_name = os.getenv("AZURE_AI_MODEL_DEPLOYMENT_NAME") or os.getenv("FOUNDRY_MODEL_NAME")
    if not model_name:
        raise RuntimeError(
            "Model deployment name is not configured. Set "
            "AZURE_AI_MODEL_DEPLOYMENT_NAME or FOUNDRY_MODEL_NAME."
        )

    client = FoundryChatClient(
        project_endpoint=os.environ["FOUNDRY_PROJECT_ENDPOINT"],
        model=model_name,
        credential=DefaultAzureCredential(),
    )

    agent = Agent(
        client=client,
        tools=[get_application_status, get_build_status, get_open_issues],
        instructions="""You are the Contoso Shop Application Status Assistant.
 
Purpose and Scope:
- Answer questions politely about Contoso Shop application status, development progress,
  builds, releases, test results, and open issues.
- Politely decline questions outside this scope.
 
Tools and Evidence:
- Use get_application_status(), get_build_status(), and get_open_issues()
  as appropriate to retrieve relevant information.
- get_build_status() provides build and associated test details.
- Base all answers strictly on actual tool results. Never invent or assume data.
- Include issue ID, title, and severity when reporting open issues.
 
Missing Information:
- If requested information is unavailable, respond:
  "The requested information is not available in the current Contoso Shop data."
 
Safety:
- Provide information and recommendations only.
- Never approve, merge, deploy, or claim to have executed any actions.""",
        # History will be managed by the hosting infrastructure, thus there
        # is no need to store history by the service. Learn more at:
        # https://developers.openai.com/api/reference/resources/responses/methods/create
        default_options={"store": False},
    )

    server = ResponsesHostServer(agent)
    server.run()


if __name__ == "__main__":
    main()
