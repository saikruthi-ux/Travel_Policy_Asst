"""Lightweight MCP Server exposing corporate travel policy tools."""
from typing import Any, Dict
from src.tools import check_employee_eligibility, validate_trip, calculate_reimbursement


class TravelMCPServer:
    def list_tools(self):
        return [
            {
                "name": "check_employee_eligibility",
                "description": "Check employee eligibility for corporate travel.",
                "parameters": {"employee_id": "string"},
            },
            {
                "name": "validate_trip",
                "description": "Validate a trip against country limits and employee eligibility.",
                "parameters": {"employee_id": "string", "trip_type": "string", "amount": "number", "time": "string"},
            },
            {
                "name": "calculate_reimbursement",
                "description": "Calculate reimbursable amount vs amount requiring review.",
                "parameters": {"trip_amount": "number", "policy_limit": "number"},
            },
        ]

    
    def call_tool(self, name: str, arguments: Dict[str, Any]) -> Dict[str, Any]:
        try:
            if name == "check_employee_eligibility":
                return check_employee_eligibility(**arguments)
            if name == "validate_trip":
                return validate_trip(**arguments)
            if name == "calculate_reimbursement":
                return calculate_reimbursement(**arguments)

            return {
                "error": f"Unknown MCP tool: {name}"
            }

        except Exception:
            return {
                "error": "The requested tool could not be executed. Please check the input and try again."
            }


if __name__ == "__main__":
    srv = TravelMCPServer()
    print("MCP Tools:", [t["name"] for t in srv.list_tools()])
    print("Sample:", srv.call_tool("check_employee_eligibility", {"employee_id": "EMP001"}))
