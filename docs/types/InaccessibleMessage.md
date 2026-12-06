#🔮 InaccessibleMessage

**This object describes a message that was deleted or is otherwise inaccessible to the bot.**

##⚙️ Properties

- **`chat`** (**[Chat](Chat.md)** ): **Chat the message belonged to**
- **`message_id`** (**`int | None`** ): **Unique message identifier inside the chat**
- **`date`** (**`int | None`** ): **Always 0. The field can be used to differentiate regular and inaccessible messages.**
