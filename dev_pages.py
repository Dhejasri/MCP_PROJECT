
from fastapi import FastAPI
from fastapi.responses import HTMLResponse

app = FastAPI()


@app.get("/", response_class=HTMLResponse)
def home():
    return """
    <h1>MCP Support Assistant</h1>
    <p>Personal development prototype for testing
    Microsoft Teams and MCP integration.</p>
    <a href="/privacy">Privacy Notice</a>
    <br>
    <a href="/terms">Terms of Use</a>
    """


@app.get("/privacy", response_class=HTMLResponse)
def privacy():
    return """
    <h1>Development Privacy Notice</h1>
    <p>This prototype processes incoming Teams messages
    to return a fixed test response.</p>
    <p>No application-level message storage or external
    LLM integration is implemented in this test version.</p>
    """


@app.get("/terms", response_class=HTMLResponse)
def terms():
    return """
    <h1>Development Terms of Use</h1>
    <p>For authorized development testing only.</p>
    <p>Not intended for production use.</p>
    <p>Do not submit confidential or sensitive information.</p>
    """
