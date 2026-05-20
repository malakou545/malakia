"""
MCP Server for Medical Diagnostic System
Provides tools for symptom analysis and care recommendations
"""
import asyncio
from mcp.server import Server
from mcp.server.stdio import stdio_server
from mcp.types import Tool, TextContent
import json


# Create MCP server instance
server = Server("medical-diagnostic-server")


@server.list_tools()
async def list_tools() -> list[Tool]:
    """List available MCP tools"""
    return [
        Tool(
            name="analyze_symptoms",
            description="Analyze patient symptoms and provide preliminary assessment",
            inputSchema={
                "type": "object",
                "properties": {
                    "symptoms": {
                        "type": "string",
                        "description": "Patient symptoms description"
                    }
                },
                "required": ["symptoms"]
            }
        ),
        Tool(
            name="get_care_guidelines",
            description="Get general care guidelines based on symptom category",
            inputSchema={
                "type": "object",
                "properties": {
                    "category": {
                        "type": "string",
                        "description": "Symptom category (respiratory, digestive, general, etc.)"
                    }
                },
                "required": ["category"]
            }
        )
    ]


@server.call_tool()
async def call_tool(name: str, arguments: dict) -> list[TextContent]:
    """Handle tool calls"""
    
    if name == "analyze_symptoms":
        symptoms = arguments.get("symptoms", "")
        
        # Simple symptom analysis (in production, this would use an LLM)
        analysis = {
            "symptoms": symptoms,
            "severity": "moderate",
            "potential_categories": ["general"],
            "recommendation": "Consultation médicale recommandée",
            "disclaimer": "Cette analyse est préliminaire et ne remplace pas un avis médical professionnel."
        }
        
        return [TextContent(
            type="text",
            text=json.dumps(analysis, ensure_ascii=False)
        )]
    
    elif name == "get_care_guidelines":
        category = arguments.get("category", "general")
        
        guidelines = {
            "respiratory": {
                "recommendations": [
                    "Repos au lit",
                    "Hydratation abondante",
                    "Surveillance de la température",
                    "Consultation si difficulté respiratoire"
                ]
            },
            "digestive": {
                "recommendations": [
                    "Diète légère",
                    "Hydratation",
                    "Éviter les aliments gras",
                    "Consultation si douleurs sévères"
                ]
            },
            "general": {
                "recommendations": [
                    "Repos",
                    "Hydratation",
                    "Surveillance des symptômes",
                    "Consultation en cas d'aggravation"
                ]
            }
        }
        
        result = guidelines.get(category, guidelines["general"])
        result["disclaimer"] = "Ces recommandations sont générales et ne remplacent pas un avis médical."
        
        return [TextContent(
            type="text",
            text=json.dumps(result, ensure_ascii=False)
        )]
    
    else:
        return [TextContent(
            type="text",
            text=json.dumps({"error": "Unknown tool"}, ensure_ascii=False)
        )]


async def main():
    """Run the MCP server"""
    async with stdio_server() as (read_stream, write_stream):
        await server.run(
            read_stream,
            write_stream,
            server.create_initialization_options()
        )


if __name__ == "__main__":
    asyncio.run(main())
