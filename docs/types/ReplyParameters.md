#🔮 ReplyParameters

**Describes reply parameters for the message that is being sent.**

##⚙️ Properties

- **`message_id`** (**`int | None`** ): **Identifier of the message that will be replied to in the current chat, or in the chat chat_id if it is specified**
- **`chat_id`** (**`int` or `str`** ): **Optional. If the message to be replied to is from a different chat, unique identifier for the chat or username of the channel (in the format @channelusername). Not supported for messages sent on behalf of a business account and messages from channel direct messages chats.**
- **`allow_sending_without_reply`** (**`bool | None`** ): **Optional. Pass True if the message should be sent even if the specified message to be replied to is not found. Always False for replies in another chat or forum topic. Always True for messages sent on behalf of a business account.**
- **`quote`** (**`str | None`** ): **Optional. Quoted part of the message to be replied to; 0-1024 characters after entities parsing. The quote must be an exact substring of the message to be replied to, including bold, italic, underline, strikethrough, spoiler, and custom_emoji entities. The message will fail to send if the quote isn't found in the original message.**
- **`quote_parse_mode`** (**`str | None`** ): **Optional. Mode for parsing entities in the quote. See formatting options for more details.**
- **`quote_entities`** (**`MessageEntity'] | None`** ): **Optional. A JSON-serialized list of special entities that appear in the quote. It can be specified instead of quote_parse_mode.**
- **`quote_rich_texts`** (**`RichText'] | None`** ): **Optional. A JSON-serialized list of quoted parts of the rich message to be replied to. Must contain one element for each quoted text of the message in the order of their appearance. Each of the following is a separate quoted text: the text of a paragraph, a heading, a preformatted block, a footer, or a mathematical expression; the text and the credit of a block quotation or a pull quotation.**
- **`quote_position`** (**`int | None`** ): **Optional. Position of the quote in the original message in UTF-16 code units**
- **`checklist_task_id`** (**`int | None`** ): **Optional. Identifier of the specific checklist task to be replied to**
- **`poll_option_id`** (**`str | None`** ): **Optional. Identifier of the specific poll option to be replied to.**
- **`ephemeral_message_id`** (**`int | None`** ): **Optional. Identifier of the ephemeral message to be replied to.**
