import os
from github import Github
from mcp.server.fastapi import Context
from mcp.server import Server
from fastapi import FastAPI
import uvicorn
from dotenv import load_dotenv

# โหลด Token
load_dotenv()
GITHUB_TOKEN = os.getenv("GITHUB_TOKEN")

app = FastAPI()
mcp_server = Server("GitHubManagerMCP")
g = Github(GITHUB_TOKEN)

@mcp_server.tool()
async def create_repository(name: str, private: bool = False) -> str:
    """สร้าง Repository ใหม่บน GitHub ของ Zintrea"""
    try:
        user = g.get_user()
        repo = user.create_repo(name, private=private)
        return f"✅ สร้าง Repository สำเร็จ: {repo.html_url}"
    except Exception as e:
        return f"❌ เกิดข้อผิดพลาด: {str(e)}"

@mcp_server.tool()
async def list_repositories() -> str:
    """แสดงรายชื่อ Repository ทั้งหมดบน GitHub"""
    try:
        user = g.get_user()
        repos = [repo.name for repo in user.get_repos()]
        return f"📂 รายชื่อโปรเจกต์ของคุณ: {', '.join(repos)}"
    except Exception as e:
        return f"❌ เกิดข้อผิดพลาด: {str(e)}"

# ติดตั้ง MCP บน FastAPI
mcp_server.install(app)

if __name__ == "__main__":
    print("🚀 GitHub Manager MCP Server is RUNNING on http://localhost:8003")
    uvicorn.run(app, host="0.0.0.0", port=8003)
