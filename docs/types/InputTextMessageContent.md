#🔮 InputTextMessageContent

**Represents the content of a text message to be sent as the result of an inline query.**

##⚙️ Properties

- **`message_text`** (**`str | None`** ): **Text of the message to be sent, 1-4096 characters**
- **`parse_mode`** (**`str | None`** ): **Optional. Mode for parsing entities in the message text. See formatting options for more
details.**
- **`entities`** (**`MessageEntity'] | None`** ): **Optional. List of special entities that appear in message text, which can be specified instead of
parse_mode**
- **`link_preview_options`** (**[LinkPreviewOptions](LinkPreviewOptions.md)** ): **Optional. Link preview generation options for the message**
