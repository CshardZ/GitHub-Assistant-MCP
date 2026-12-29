from mcp.server import MCPServer
from pydantic import Field
from core.github import GithubClient


# Server instance
mcp = MCPServer("Github MCP Server")

# Github API client
github = GithubClient()

# Tools
@mcp.tool(
    name="list_repositories", 
    description="Get all the repositories."
)
def list_repositories() -> list[str]:
    response = github.client.get("/user/repos")

    return [
        repository['name'] for repository in response.json()
    ]


@mcp.tool(
    name="list_repository_commits",
    description=(
        "List commits for the given repository. "
        "Can be used to understand the project's development history "
        "and infer what the repository is about based on its commits."
    )
)
def list_repository_commits(
    repository: str = Field(description="Name of the github repository")
) -> list[str]:
    response = github.client.get(f"/repos/{github.GITHUB_USERNAME}/{repository}/commits")
    response.raise_for_status()

    return [
        item['commit']['message'] for item in response.json()
    ]


@mcp.tool(
    name="get_repository_language",
    description="Get the programming languages used in a repository."
)
def get_repository_language(
    repository: str = Field(description="Name of the GitHub repository")
) -> dict:
    response = github.client.get(
        f"/repos/{github.GITHUB_USERNAME}/{repository}/languages"
    )
    response.raise_for_status()

    return response.json()


@mcp.tool(
    name="get_repository_description",
    description="Get the description or about information of a repository."
)
def get_repository_description(
    repository: str = Field(description="Name of the GitHub repository")
) -> str | None:
    response = github.client.get(
        f"/repos/{github.GITHUB_USERNAME}/{repository}"
    )
    response.raise_for_status()

    return response.json().get("description")

if __name__ == "__main__":
    mcp.run(transport="streamable-http") # defaults to localhost port 8000
