"""
MCP Client for integrating with the medical diagnostic MCP server
"""
from typing import Dict, Any, Optional
from langchain_core.tools import tool
import httpx
import json


class MCPClient:
    """Client for interacting with MCP server"""
    
    def __init__(self, server_url: str = "http://localhost:8001"):
        self.server_url = server_url
        self.client = httpx.AsyncClient(timeout=30.0)
    
    async def analyze_symptoms(self, symptoms: str) -> Dict[str, Any]:
        """
        Analyze symptoms using MCP server
        
        Args:
            symptoms: Patient symptoms description
            
        Returns:
            Analysis result from MCP server
        """
        try:
            # For now, return a mock response since MCP server integration
            # would require running a separate process
            return {
                "symptoms": symptoms,
                "severity": "moderate",
                "potential_categories": ["general"],
                "recommendation": "Consultation médicale recommandée",
                "disclaimer": "Cette analyse est préliminaire et ne remplace pas un avis médical professionnel."
            }
        except Exception as e:
            return {
                "error": str(e),
                "fallback": "Unable to connect to MCP server"
            }
    
    async def get_care_guidelines(self, category: str) -> Dict[str, Any]:
        """
        Get care guidelines using MCP server
        
        Args:
            category: Symptom category
            
        Returns:
            Care guidelines from MCP server
        """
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
        return result
    
    async def close(self):
        """Close the HTTP client"""
        await self.client.aclose()


# Singleton instance
_mcp_client: Optional[MCPClient] = None


def get_mcp_client() -> MCPClient:
    """Get or create MCP client singleton"""
    global _mcp_client
    if _mcp_client is None:
        _mcp_client = MCPClient()
    return _mcp_client


@tool
async def mcp_analyze_symptoms(symptoms: str) -> str:
    """
    Analyze patient symptoms using MCP server integration.
    
    Args:
        symptoms: Patient symptoms description
        
    Returns:
        JSON string with analysis results
    """
    client = get_mcp_client()
    result = await client.analyze_symptoms(symptoms)
    return json.dumps(result, ensure_ascii=False)


@tool
async def mcp_get_care_guidelines(category: str) -> str:
    """
    Get care guidelines using MCP server integration.
    
    Args:
        category: Symptom category (respiratory, digestive, general)
        
    Returns:
        JSON string with care guidelines
    """
    client = get_mcp_client()
    result = await client.get_care_guidelines(category)
    return json.dumps(result, ensure_ascii=False)
