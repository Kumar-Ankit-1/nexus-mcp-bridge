# Nexus-MCP: Enterprise Data Vault & AI Bridge

Nexus-MCP is a production-grade **Model Context Protocol (MCP)** server designed to bridge the gap between unstructured enterprise data (GitHub/ERPs) and Large Language Models.

## 🌟 Key Features
- **Stateless MCP Sync:** Real-time synchronization of GitHub issues into a secure vector vault.
- **Hybrid Search:** Combines semantic embedding search with metadata filtering for high-precision RAG.
- **Production-Ready CI/CD:** Automated security scanning (Bandit) and Dockerized deployment.
- **Cloud-Native:** Optimized for AWS Lambda/Fargate with health monitoring.

## 🚀 Quick Start
1. **Clone & Setup:**
   ```bash
   git clone [https://github.com/yourusername/nexus-mcp.git](https://github.com/yourusername/nexus-mcp.git)
   cp .env.example .env
   pip install -r requirements.txt````
2. **Run Locally:**
   ```bash
   python app/main.py
   ```
3. **Connect to Claude Desktop:**
Add this to your claude_desktop_config.json:

```json
"mcpServers": {
  "nexus": {
    "command": "python",
    "args": ["/path/to/app/main.py"]
  }
}````

