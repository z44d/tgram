#🔧 send_shared_widget

**Use this method to resend a shared widget created by the bot. Currently, in the production environment,**

##⚙️ Parameters

- **`chat_id`** (**`int | str`** ): **Unique identifier for the target chat or username of the target supergroup in the format @username**
- **`widget_id`** (**`str`** ): **Unique identifier of the shared widget**
- **`message_thread_id`** (**`int | None`** ) (`optional`): **Unique identifier for the target message thread (topic) of a forum;
for forum supergroups and private chats of bots with forum topic mode enabled only**
- **`chat_data`** (**`str | None`** ) (`optional`): **Data of the widget, which is specific to the message, 0-1024 bytes**
- **`caption`** (**`str | None`** ) (`optional`): **Widget caption, 0-1024 characters after entities parsing**
- **`parse_mode`** (**`Literal`** ) (`optional`): **Mode for parsing entities in the widget caption**
- **`caption_entities`** (**`MessageEntity] | None`** ) (`optional`): **A JSON-serialized list of special entities that appear in the caption;
can be specified instead of parse_mode**
- **`show_caption_above_media`** (**`bool | None`** ) (`optional`): **Pass True if the caption must be shown above the widget**
- **`disable_notification`** (**`bool | None`** ) (`optional`): **Sends the message silently. Users will receive a notification with no sound.**
- **`protect_content`** (**`bool | None`** ) (`optional`): **Protects the contents of the sent message from forwarding and saving**
- **`allow_paid_broadcast`** (**`bool | None`** ) (`optional`): **Pass True to allow up to 1000 messages per second, ignoring broadcasting
limits for a fee of 0.1 Telegram Stars per message.**
- **`message_effect_id`** (**`str | None`** ) (`optional`): **Unique identifier of the message effect to be added to the message;
for private chats only**
- **`reply_parameters`** (**[ReplyParameters](../types/ReplyParameters.md)** ) (`optional`): **Description of the message to reply to**
- **`reply_markup`** (**[ForceReply](../types/ForceReply.md)** ) (`optional`): **Additional interface options. A JSON-serialized object for an inline keyboard,
custom reply keyboard, instructions to remove a reply keyboard or to force a reply from the user.**

##📲 Returns

#### [Message](../types/Message.md)

##📀 Examples

-🪫 **Required Parameters**

```python
await bot.send_shared_widget(
    chat_id=your_chat_id_here,
    widget_id=your_widget_id_here
)
```

-🔋 **All Parameters**

```python
await bot.send_shared_widget(
    chat_id=your_chat_id_here,
    widget_id=your_widget_id_here,
    message_thread_id=your_message_thread_id_here,
    chat_data=your_chat_data_here,
    caption=your_caption_here,
    parse_mode=your_parse_mode_here,
    caption_entities=your_caption_entities_here,
    show_caption_above_media=your_show_caption_above_media_here,
    disable_notification=your_disable_notification_here,
    protect_content=your_protect_content_here,
    allow_paid_broadcast=your_allow_paid_broadcast_here,
    message_effect_id=your_message_effect_id_here,
    reply_parameters=your_reply_parameters_here,
    reply_markup=your_reply_markup_here
)
```
