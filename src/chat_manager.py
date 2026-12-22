
import json
import os
from datetime import datetime


class ChatManager:

    def __init__(self, folder="chat_history"):
        self.folder = folder
        os.makedirs(self.folder, exist_ok=True)

    def save_chat(self, chat_id, messages):
        """Save a conversation as a JSON file."""
        file_path = os.path.join(self.folder, f"{chat_id}.json")

        chat_data = {
            "chat_id": chat_id,
            "updated_at": datetime.now().isoformat(),
            "messages": messages
        }

        with open(file_path, "w", encoding="utf-8") as file:
            json.dump(chat_data, file, indent=4, ensure_ascii=False)

    def load_chat(self, chat_id):
        """Load a previously saved conversation."""
        file_path = os.path.join(self.folder, f"{chat_id}.json")

        if not os.path.exists(file_path):
            return None

        with open(file_path, "r", encoding="utf-8") as file:
            return json.load(file)

    def list_chats(self):
        """List all saved conversations."""
        chats = []

        for filename in os.listdir(self.folder):
            if filename.endswith(".json"):
                file_path = os.path.join(self.folder, filename)

                with open(file_path, "r", encoding="utf-8") as file:
                    chats.append(json.load(file))

        return sorted(
            chats,
            key=lambda chat: chat.get("updated_at", ""),
            reverse=True
        )

    def delete_chat(self, chat_id):
        """Delete a saved conversation."""
        file_path = os.path.join(self.folder, f"{chat_id}.json")

        if os.path.exists(file_path):
            os.remove(file_path)
            return True

        return False
