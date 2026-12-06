#🔧 edit_message_reply_markup

**Use this method to edit only the reply markup of messages.**

##⚙️ Parameters

- **`business_connection_id`** (**`str | None`** ) (`optional`)
- **`chat_id`** (**`int | str | None`** ) (`optional`)
- **`message_id`** (**`int | None`** ) (`optional`)
- **`inline_message_id`** (**`str | None`** ) (`optional`)
- **`reply_markup`** (**[InlineKeyboardMarkup](../types/InlineKeyboardMarkup.md)** ) (`optional`)

##📲 Returns

#### `Message | bool`

##📀 Examples


-🔋 **All Parameters**

```python
await bot.edit_message_reply_markup(
    business_connection_id=your_business_connection_id_here,
    chat_id=your_chat_id_here,
    message_id=your_message_id_here,
    inline_message_id=your_inline_message_id_here,
    reply_markup=your_reply_markup_here
)
```
