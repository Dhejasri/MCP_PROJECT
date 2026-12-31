# Microsoft Teams Bot – MCP Integration Prototype

A Python-based Microsoft Teams bot prototype designed to integrate Model Context Protocol (MCP) and Large Language Models (LLMs) with a conversational messaging interface.

The project explores how users can interact with AI-powered tools directly through Microsoft Teams without requiring a separate frontend application.

## Project Objectives

- Develop a Microsoft Teams bot using Python.
- Establish secure communication using WebSocket-based Socket Mode.
- Authenticate using Microsoft Entra ID.
- Explore personal app sideloading in Microsoft Teams.
- Prepare the bot for integration with MCP servers and LLM-powered agents.
- Enable future email automation and database retrieval through conversational commands.

## Technology Stack

| Technology | Purpose |
|---|---|
| Python 3.12 | Backend development |
| Microsoft Teams SDK | Bot development |
| Microsoft Entra ID | Authentication |
| OAuth 2.0 | Access token generation |
| WebSocket | Real-time communication |
| Azure SignalR | Socket Mode communication |
| FastAPI | Local development policy pages |
| Uvicorn | HTTPS development server |
| Microsoft 365 Agents Toolkit CLI | App validation and sideloading |
| python-dotenv | Environment configuration |
| MCP | Planned tool integration |
| Gemini LLM | Planned intelligent tool selection |

## Architecture

```mermaid
flowchart TD
    A[Microsoft Teams User] <--> B[Microsoft Teams Platform]
    B <--> C[Socket Mode / WebSocket]
    C <--> D[Python Teams Bot]
    D -. Planned .-> E[Gemini LLM Agent]
    E -.-> F[MCP Client]
    F -.-> G[MCP Server]
    G -.-> H[Email Tools]
    G -.-> I[Database Tools]
```

The Microsoft Teams bot and Socket Mode connection have been implemented. MCP and LLM integration with the Teams message handler is planned for the next development phase.

## Project Structure

```text
teams-mcp-bot/
│
├── teams_bot.py
├── dev_pages.py
├── requirements.txt
├── .env.example
├── .gitignore
├── README.md
│
└── appPackage/
    ├── manifest.json
    ├── color.png
    └── outline.png
```

## Prerequisites

- Python 3.12
- Node.js and npm
- Microsoft 365 work or school development account
- Microsoft Teams Developer Portal access
- Permission to install custom Teams applications

## Installation

### 1. Create a virtual environment

```bash
python -m venv venv
```

Activate the virtual environment on Windows:

```powershell
.\venv\Scripts\Activate.ps1
```

### 2. Install dependencies

```bash
pip install microsoft-teams-apps==2.3.1 python-dotenv fastapi uvicorn
```

### 3. Configure environment variables

Create a `.env` file in the project root.

```env
CLIENT_ID=your_bot_client_id
CLIENT_SECRET=your_bot_client_secret
TENANT_ID=your_tenant_id
```

Never commit the `.env` file to version control.

### 4. Register the Teams bot

1. Open the Microsoft Teams Developer Portal.
2. Create a new Teams application.
3. Register a bot.
4. Select Socket Mode as the delivery method.
5. Generate a client secret.
6. Configure the bot with personal scope.
7. Update the environment variables with your development credentials.

Developer Portal:

https://dev.teams.microsoft.com/

### 5. Run the Python bot

```bash
python teams_bot.py
```

Successful connection logs:

```text
Teams credentials loaded successfully.
Starting Microsoft Teams bot...
Delivery method: Socket mode
Teams app initialized successfully
Teams app started successfully
```

During development testing, Microsoft authentication, WebSocket negotiation and the SignalR handshake were also successfully verified.

### 6. Install Microsoft 365 Agents Toolkit CLI

```powershell
npm.cmd install -g @microsoft/m365agentstoolkit-cli
```

Verify installation:

```powershell
atk.cmd --version
```

### 7. Validate the application manifest

```powershell
atk.cmd validate --manifest-file .\appPackage\manifest.json --interactive false
```

Create the application package:

```powershell
Compress-Archive -Path .\appPackage\* -DestinationPath .\appPackage-dev.zip -Force
```

Validate the package:

```powershell
atk.cmd validate --package-file .\appPackage-dev.zip --interactive false
```

### 8. Sideload the application

```powershell
atk.cmd install --file-path appPackage-dev.zip --scope Personal --interactive false
```

Retrieve application registration information:

```powershell
atk.cmd launchinfo --manifest-id YOUR_MANIFEST_ID --interactive false
```

## Implementation Status

| Feature | Status |
|---|---|
| Python bot implementation | Completed |
| Teams SDK configuration | Completed |
| Microsoft Entra authentication | Verified |
| OAuth token generation | Verified |
| Socket Mode connection | Verified |
| WebSocket handshake | Verified |
| Azure SignalR handshake | Verified |
| Application manifest validation | 63/63 rules passed |
| Personal sideload registration | Verified |
| Teams chat accessibility | Blocked by permissions |
| End-to-end message testing | Pending |
| MCP integration | Planned |
| Gemini integration | Planned |
| Database integration | Planned |

## Challenges and Findings

### Teams application permissions

Although the application was successfully registered and recognized as a sideloaded application, the Teams client denied access to the bot.

The following components were independently verified:

- Microsoft authentication.
- Bot credentials.
- WebSocket connectivity.
- SignalR handshake.
- Manifest and package validation.
- Personal application registration.

The remaining limitation is Teams application accessibility. The exact administrative policy requires verification by an authorized tenant administrator.

### Outlook vs Teams sideloading

Outlook add-ins and Teams applications use different installation mechanisms and administrative policies.

Successful Outlook add-in sideloading does not guarantee permission to install custom Teams applications.

### Socket Mode

Socket Mode allows a development bot to establish an outbound WebSocket connection to Microsoft services without exposing a public HTTPS messaging endpoint.

Socket Mode is a development-oriented feature and is subject to Microsoft platform limitations.

## Security Considerations

- Store credentials in environment variables.
- Never commit client secrets or access tokens.
- Avoid publishing raw debug logs containing authentication information.
- Restrict future bot access to authorized users.
- Require explicit user approval before executing sensitive operations.
- Use read-only database credentials for retrieval tools.
- Do not expose company information to external LLM providers without authorization.
- Use synthetic or personal test data during development.

## Future Enhancements

- Integrate the existing MCP client with the Teams message handler.
- Enable Gemini-based dynamic tool selection.
- Implement multi-step MCP tool execution.
- Add email search, summarization and reply generation.
- Implement human-in-the-loop approval for sending emails.
- Add read-only database retrieval tools.
- Implement user authentication and authorization.
- Add conversation history and session management.
- Explore alternative messaging platforms for personal development.

## Key Learnings

This project provided practical experience with:

- Microsoft Teams bot development
- OAuth 2.0 authentication
- Microsoft Entra ID
- WebSocket communication
- Azure SignalR
- Application manifest configuration
- Microsoft 365 application sideloading
- SDK integration and debugging
- Enterprise application governance
- Secure credential management
- AI agent architecture

## References

- [Microsoft Teams Developer Portal](https://dev.teams.microsoft.com/)
- [Microsoft Teams Developer Documentation](https://learn.microsoft.com/en-us/microsoftteams/platform/)
- [Teams App Setup Policies](https://learn.microsoft.com/en-us/microsoftteams/teams-app-setup-policies)
- [Model Context Protocol](https://modelcontextprotocol.io/)
- [Google Gemini API](https://ai.google.dev/)

## Author

**Dhejasri K**

Python Developer | Backend Development | AI Automation | MCP

## Disclaimer

This repository is an independent learning and development prototype. It is not a production-ready application or an official product of any organization. Microsoft Teams chat functionality remains subject to account eligibility and administrative permissions.
