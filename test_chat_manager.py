
from src.chat_manager import ChatManager

try:
    manager = ChatManager()

    chat_id = "test_chat_001"

    messages = [
        {
            "role": "user",
            "content": "What is Artificial Intelligence?"
        },
        {
            "role": "assistant",
            "content": "AI enables machines to perform intelligent tasks."
        }
    ]

    # Save conversation
    manager.save_chat(chat_id, messages)
    print("CHAT SAVED SUCCESSFULLY!")

    # Load conversation
    loaded_chat = manager.load_chat(chat_id)
    print("\nCHAT LOADED SUCCESSFULLY!")
    print(loaded_chat)

    # List conversations
    chats = manager.list_chats()
    print("\nTOTAL SAVED CHATS:", len(chats))

    # Delete test conversation
    deleted = manager.delete_chat(chat_id)
    print("\nCHAT DELETED:", deleted)

except Exception as e:
    print("CHAT MANAGER TEST FAILED!")
    print(e)
