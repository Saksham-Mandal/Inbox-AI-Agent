TOOLS = [
    {
        "type": "function",
        "name": "search_emails",
        "description": (
            "Search the user's Gmail messages using Gmail search syntax. "
            "Use this tool to find message IDs that match the user's request."
        ),
        "parameters": {
            "type": "object",
            "properties": {
                "query": {
                    "type": "string",
                    "description": (
                        "A Gmail search query, such as 'is:unread', "
                        "'from:linkedin.com', or 'after:2026/07/13'."
                    ),
                },
                "max_results": {
                    "type": "integer",
                    "description": (
                        "The maximum number of matching emails to return."
                    ),
                    "minimum": 1,
                    "maximum": 50,
                },
            },
            "required": ["query", "max_results"],
            "additionalProperties": False,
        },
        "strict": True,
    },
    {
        "type": "function",
        "name": "read_email",
        "description": (
            "Read one Gmail message and return its sender, subject, date, "
            "and body. Use the message ID returned by search_emails."
        ),
        "parameters": {
            "type": "object",
            "properties": {
                "message_id": {
                    "type": "string",
                    "description": "The Gmail message ID to read.",
                },
            },
            "required": ["message_id"],
            "additionalProperties": False,
        },
        "strict": True,
    },
]