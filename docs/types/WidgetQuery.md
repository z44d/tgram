#🔮 WidgetQuery

**This object represents an incoming query from a widget in a message sent by the bot or via the bot.**

##⚙️ Properties

- **`id`** (**`str | None`** ): **Unique identifier for this query**
- **`from_user`** (**[User](User.md)** ): **Sender**
- **`chat`** (**[Chat](Chat.md)** ): **Optional. Chat with the message containing the widget; omitted if the widget is in an
inline message**
- **`message_id`** (**`int | None`** ): **Optional. Identifier of the message containing the widget; omitted if the widget is
in an inline message**
- **`inline_message_id`** (**`str | None`** ): **Optional. Identifier of the inline message containing the widget**
- **`chat_instance`** (**`str | None`** ): **Global identifier, uniquely corresponding to the chat to which the message with
the widget was sent**
- **`chat_type`** (**`str | None`** ): **Optional. For widgets in inline messages, type of the chat to which the message was
sent. Can be either “sender” for a private chat with the inline query sender, “private”, “group”,
“supergroup”, or “channel”.**
- **`type`** (**`WidgetQueryType`** ): **Type of the query**
- **`data`** (**`str | None`** ): **Data of the query, 1-64 bytes**
- **`widget_id`** (**`str | None`** ): **Optional. Unique identifier of the shared widget, which sent the query;
omitted if the widget isn't shared**
