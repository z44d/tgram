#🔧 delete_ephemeral_message

**Use this method to delete an ephemeral message. Note that it is not guaranteed that the user will receive**

##⚙️ Parameters

- **`chat_id`** (**`int | str`** ): **Unique identifier for the target chat or username of the target supergroup in the format @username**
- **`receiver_user_id`** (**`int`** ): **Identifier of the user who received the message**
- **`ephemeral_message_id`** (**`int`** ): **Identifier of the ephemeral message to delete**

##📲 Returns

#### `bool`

##📀 Examples

-🪫 **Required Parameters**

```python
await bot.delete_ephemeral_message(
    chat_id=your_chat_id_here,
    receiver_user_id=your_receiver_user_id_here,
    ephemeral_message_id=your_ephemeral_message_id_here
)
```
