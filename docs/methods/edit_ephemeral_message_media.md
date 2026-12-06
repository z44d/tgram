#🔧 edit_ephemeral_message_media

**Use this method to edit the media of an ephemeral message. Note that it is not guaranteed that the user**

##⚙️ Parameters

- **`chat_id`** (**`int | str`** ): **Unique identifier for the target chat or username of the target supergroup in the format @username**
- **`receiver_user_id`** (**`int`** ): **Identifier of the user who received the message**
- **`ephemeral_message_id`** (**`int`** ): **Identifier of the ephemeral message to edit**
- **`media`** (**[InputMediaAnimation](../types/InputMediaAnimation.md) or [InputMediaAudio](../types/InputMediaAudio.md) or [InputMediaDocument](../types/InputMediaDocument.md) or [InputMediaLivePhoto](../types/InputMediaLivePhoto.md) or [InputMediaPhoto](../types/InputMediaPhoto.md) or [InputMediaVideo](../types/InputMediaVideo.md) or [InputMediaVoiceNote](../types/InputMediaVoiceNote.md)** ): **A JSON-serialized object for the new media content of the message**
- **`reply_markup`** (**[InlineKeyboardMarkup](../types/InlineKeyboardMarkup.md)** ) (`optional`): **A JSON-serialized object for an inline keyboard**

##📲 Returns

#### `Message | bool`

##📀 Examples

-🪫 **Required Parameters**

```python
await bot.edit_ephemeral_message_media(
    chat_id=your_chat_id_here,
    receiver_user_id=your_receiver_user_id_here,
    ephemeral_message_id=your_ephemeral_message_id_here,
    media=your_media_here
)
```

-🔋 **All Parameters**

```python
await bot.edit_ephemeral_message_media(
    chat_id=your_chat_id_here,
    receiver_user_id=your_receiver_user_id_here,
    ephemeral_message_id=your_ephemeral_message_id_here,
    media=your_media_here,
    reply_markup=your_reply_markup_here
)
```
