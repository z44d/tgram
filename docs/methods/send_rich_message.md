#🔧 send_rich_message

**Use this method to send a rich message.**

##⚙️ Parameters

- **`chat_id`** (**`int | str | None`** ) (`optional`): **Unique identifier for the target chat or username of the target channel (in the format @channelusername); required unless the message is sent as an ephemeral reply to a callback query**
- **`rich_message`** (**`InputRichMessage | None`** ) (`optional`): **Rich message to send**
- **`business_connection_id`** (**`str | None`** ) (`optional`): **Unique identifier of the business connection on behalf of which the message will be sent**
- **`message_thread_id`** (**`int | None`** ) (`optional`): **Unique identifier for the target message thread (topic) of the forum; for forum supergroups only**
- **`disable_notification`** (**`bool | None`** ) (`optional`): **Sends the message silently. Users will receive a notification with no sound.**
- **`protect_content`** (**`bool | None`** ) (`optional`): **If True, the message content will be hidden for all users except for the target user**
- **`message_effect_id`** (**`str | None`** ) (`optional`): **Unique identifier for the message effect**
- **`reply_parameters`** (**`ReplyParameters | None`** ) (`optional`): **Reply parameters.**
- **`reply_markup`** (**[ForceReply](../types/ForceReply.md)** ) (`optional`): **Additional interface options.**
- **`allow_paid_broadcast`** (**`bool | None`** ) (`optional`): **Pass True to allow up to 1000 messages per second, ignoring broadcasting limits for a fee of 0.1 Telegram Stars per message.**
- **`ephemeral_message_parameters`** (**`EphemeralMessageParameters | None`** ) (`optional`): **A JSON-serialized object containing the parameters of the ephemeral message to send**

##📲 Returns

#### [Message](../types/Message.md)

##📀 Examples


-🔋 **All Parameters**

```python
await bot.send_rich_message(
    chat_id=your_chat_id_here,
    rich_message=your_rich_message_here,
    business_connection_id=your_business_connection_id_here,
    message_thread_id=your_message_thread_id_here,
    disable_notification=your_disable_notification_here,
    protect_content=your_protect_content_here,
    message_effect_id=your_message_effect_id_here,
    reply_parameters=your_reply_parameters_here,
    reply_markup=your_reply_markup_here,
    allow_paid_broadcast=your_allow_paid_broadcast_here,
    ephemeral_message_parameters=your_ephemeral_message_parameters_here
)
```
