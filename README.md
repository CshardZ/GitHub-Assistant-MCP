# GitHub-Assistant-MCP

A simple learning project exploring the **Model Context Protocol (MCP)** using GitHub's REST API and OpenAI models.

## Overview

This project consists of:
- **MCP Server:** Exposes GitHub REST API functionality as MCP tools.
- **MCP Client:** Connects to the MCP server and handles tool discovery and execution.
- **OpenAI Integration:** Uses an OpenAI model to understand user queries and decide which tools to call.
- **Rich CLI Interface** to run and use the agent.

The available tools are limited and provide basic GitHub repository information.

## Tech Stack

- Python
- FastMCP / MCP
- OpenAI API
- GitHub REST API

--- 

This is a small learning project built to understand MCP architecture, tool exposure, tool discovery, and LLM-driven tool calling.


## Screenshots

![image1](./assets/screenshot1.png)
![image2](./assets/screenshot2.png)