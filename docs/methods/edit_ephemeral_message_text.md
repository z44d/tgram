#🔧 edit_ephemeral_message_text

**Use this method to edit an ephemeral text or rich message. Note that it is not guaranteed that the user**

##⚙️ Parameters

- **`chat_id`** (**`int | str`** ): **Unique identifier for the target chat or username of the target supergroup in the format @username**
- **`receiver_user_id`** (**`int`** ): **Identifier of the user who received the message**
- **`ephemeral_message_id`** (**`int`** ): **Identifier of the ephemeral message to edit**
- **`text`** (**`str | None`** ) (`optional`): **New text of the message, 1-4096 characters after entity parsing; required if rich_message isn't specified**
- **`parse_mode`** (**`Literal`** ) (`optional`): **Mode for parsing entities in the message text**
- **`entities`** (**`MessageEntity] | None`** ) (`optional`): **A JSON-serialized list of special entities that appear in message text; can be specified instead of parse_mode**
- **`rich_message`** (**[InputRichMessage](../types/InputRichMessage.md)** ) (`optional`): **New rich content of the message; required if text isn't specified**
- **`link_preview_options`** (**[LinkPreviewOptions](../types/LinkPreviewOptions.md)** ) (`optional`): **Link preview generation options for the message**
- **`reply_markup`** (**[InlineKeyboardMarkup](../types/InlineKeyboardMarkup.md)** ) (`optional`): **A JSON-serialized object for an inline keyboard**

##📲 Returns

#### `Message | bool`

##📀 Examples

-🪫 **Required Parameters**

```python
await bot.edit_ephemeral_message_text(
    chat_id=your_chat_id_here,
    receiver_user_id=your_receiver_user_id_here,
    ephemeral_message_id=your_ephemeral_message_id_here
)
```

-🔋 **All Parameters**

```python
await bot.edit_ephemeral_message_text(
    chat_id=your_chat_id_here,
    receiver_user_id=your_receiver_user_id_here,
    ephemeral_message_id=your_ephemeral_message_id_here,
    text=your_text_here,
    parse_mode=your_parse_mode_here,
    entities=your_entities_here,
    rich_message=your_rich_message_here,
    link_preview_options=your_link_preview_options_here,
    reply_markup=your_reply_markup_here
)
```
