#🔧 edit_ephemeral_message_caption

**Use this method to edit the caption of an ephemeral message. Note that it is not guaranteed that the user**

##⚙️ Parameters

- **`chat_id`** (**`int | str`** ): **Unique identifier for the target chat or username of the target supergroup in the format @username**
- **`receiver_user_id`** (**`int`** ): **Identifier of the user who received the message**
- **`ephemeral_message_id`** (**`int`** ): **Identifier of the ephemeral message to edit**
- **`caption`** (**`str | None`** ) (`optional`): **New caption of the message, 0-1024 characters after entities parsing**
- **`parse_mode`** (**`Literal`** ) (`optional`): **Mode for parsing entities in the message caption**
- **`caption_entities`** (**`MessageEntity] | None`** ) (`optional`): **A JSON-serialized list of special entities that appear in the caption; can be specified instead of parse_mode**
- **`show_caption_above_media`** (**`bool | None`** ) (`optional`): **Pass True if the caption must be shown above the message media.
Supported only for animation, live photo, photo and video messages.**
- **`reply_markup`** (**[InlineKeyboardMarkup](../types/InlineKeyboardMarkup.md)** ) (`optional`): **A JSON-serialized object for an inline keyboard**

##📲 Returns

#### `Message | bool`

##📀 Examples

-🪫 **Required Parameters**

```python
await bot.edit_ephemeral_message_caption(
    chat_id=your_chat_id_here,
    receiver_user_id=your_receiver_user_id_here,
    ephemeral_message_id=your_ephemeral_message_id_here
)
```

-🔋 **All Parameters**

```python
await bot.edit_ephemeral_message_caption(
    chat_id=your_chat_id_here,
    receiver_user_id=your_receiver_user_id_here,
    ephemeral_message_id=your_ephemeral_message_id_here,
    caption=your_caption_here,
    parse_mode=your_parse_mode_here,
    caption_entities=your_caption_entities_here,
    show_caption_above_media=your_show_caption_above_media_here,
    reply_markup=your_reply_markup_here
)
```
