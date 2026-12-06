#🔧 edit_message_widget_data

**Use this method to edit data of a widget in a message sent by the bot or via the bot (for inline bots).**

##⚙️ Parameters

- **`chat_id`** (**`int | str | None`** ) (`optional`): **Required if inline_message_id is not specified. Unique identifier for the target chat
or username of the target supergroup in the format @username**
- **`message_id`** (**`int | None`** ) (`optional`): **Required if inline_message_id is not specified. Identifier of the message with the widget.**
- **`inline_message_id`** (**`str | None`** ) (`optional`): **Required if chat_id and message_id are not specified. Identifier of the inline message.**
- **`public_data`** (**`str | None`** ) (`optional`): **New public data of the widget, 0-1024 bytes; pass an empty string to remove the public data.
If omitted, then the public data isn't changed.**
- **`chat_data`** (**`str | None`** ) (`optional`): **New data of the widget, which is specific to the message, 0-1024 bytes; pass an empty string
to remove the data. If omitted, then the data isn't changed.**

##📲 Returns

#### `bool`

##📀 Examples


-🔋 **All Parameters**

```python
await bot.edit_message_widget_data(
    chat_id=your_chat_id_here,
    message_id=your_message_id_here,
    inline_message_id=your_inline_message_id_here,
    public_data=your_public_data_here,
    chat_data=your_chat_data_here
)
```
