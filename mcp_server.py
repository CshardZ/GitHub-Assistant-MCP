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
    name='list_repository_commits', 
    description='List all commits for the given repository.'
)
def list_repository_commits(
    repository: str = Field(description="Name of the github repository")
) -> list[str]:
    response = github.client.get(f"/repos/{github.GITHUB_USERNAME}/{repository}/commits")
    response.raise_for_status()

    return [
        item['commit']['message'] for item in response.json()
    ]



if __name__ == "__main__":
    mcp.run(transport="streamable-http") # defaults to localhost port 8000
