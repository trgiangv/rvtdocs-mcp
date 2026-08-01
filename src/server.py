from mcp.server import MCPServer

from .tools import register_all

app = MCPServer("rvtdocs-mcp-py")

register_all(app)


def main() -> None:
    app.run()


if __name__ == "__main__":
    main()
