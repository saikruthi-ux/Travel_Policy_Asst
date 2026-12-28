from typing import Dict, List


class ChatMemory:
    """Maintains recent multi-turn conversation messages."""

    def __init__(self, max_turns: int = 10):
        self.max_turns = max_turns
        self.messages: List[Dict[str, str]] = []

    def add(self, role: str, content: str, source: str = "") -> None:
        self.messages.append({"role": role, "content": content, "source": source})
        limit = self.max_turns * 2
        if len(self.messages) > limit:
            self.messages = self.messages[-limit:]

    def get_history(self) -> List[Dict[str, str]]:
        return list(self.messages)

    def last_user_message(self) -> str:
        for entry in reversed(self.messages):
            if entry["role"] == "user":
                return entry["content"]
        return ""

    def clear(self) -> None:
        self.messages.clear()
