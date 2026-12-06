#🔧 edit_ephemeral_message_reply_markup

**Use this method to edit only the reply markup of an ephemeral message. Note that it is not guaranteed**

##⚙️ Parameters

- **`chat_id`** (**`int | str`** ): **Unique identifier for the target chat or username of the target supergroup in the format @username**
- **`receiver_user_id`** (**`int`** ): **Identifier of the user who received the message**
- **`ephemeral_message_id`** (**`int`** ): **Identifier of the ephemeral message to edit**
- **`reply_markup`** (**[InlineKeyboardMarkup](../types/InlineKeyboardMarkup.md)** ) (`optional`): **A JSON-serialized object for an inline keyboard**

##📲 Returns

#### `Message | bool`

##📀 Examples

-🪫 **Required Parameters**

```python
await bot.edit_ephemeral_message_reply_markup(
    chat_id=your_chat_id_here,
    receiver_user_id=your_receiver_user_id_here,
    ephemeral_message_id=your_ephemeral_message_id_here
)
```

-🔋 **All Parameters**

```python
await bot.edit_ephemeral_message_reply_markup(
    chat_id=your_chat_id_here,
    receiver_user_id=your_receiver_user_id_here,
    ephemeral_message_id=your_ephemeral_message_id_here,
    reply_markup=your_reply_markup_here
)
```
