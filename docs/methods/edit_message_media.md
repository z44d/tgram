#🔧 edit_message_media

**Use this method to edit animation, audio, document, photo, or video messages, or to add media to text messages.**

##⚙️ Parameters

- **`media`** (**[InputMediaAnimation](../types/InputMediaAnimation.md) or [InputMediaAudio](../types/InputMediaAudio.md) or [InputMediaDocument](../types/InputMediaDocument.md) or [InputMediaLivePhoto](../types/InputMediaLivePhoto.md) or [InputMediaPhoto](../types/InputMediaPhoto.md) or [InputMediaVideo](../types/InputMediaVideo.md) or [InputMediaVoiceNote](../types/InputMediaVoiceNote.md)** )
- **`business_connection_id`** (**`str | None`** ) (`optional`)
- **`chat_id`** (**`int | str | None`** ) (`optional`)
- **`message_id`** (**`int | None`** ) (`optional`)
- **`inline_message_id`** (**`str | None`** ) (`optional`)
- **`reply_markup`** (**[InlineKeyboardMarkup](../types/InlineKeyboardMarkup.md)** ) (`optional`)

##📲 Returns

#### `Message | bool`

##📀 Examples

-🪫 **Required Parameters**

```python
await bot.edit_message_media(
    media=your_media_here
)
```

-🔋 **All Parameters**

```python
await bot.edit_message_media(
    media=your_media_here,
    business_connection_id=your_business_connection_id_here,
    chat_id=your_chat_id_here,
    message_id=your_message_id_here,
    inline_message_id=your_inline_message_id_here,
    reply_markup=your_reply_markup_here
)
```
