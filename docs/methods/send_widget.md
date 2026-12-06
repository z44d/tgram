#🔧 send_widget

**Use this method to send a message with an HTML widget. Currently, in the production environment,**

##⚙️ Parameters

- **`chat_id`** (**`int | str`** ): **Unique identifier for the target chat or username of the target supergroup in the format @username**
- **`html`** (**`str`** ): **HTML code of the widget, 1-32768 bytes. The code must not exceed 4096 bytes when compressed
by zlib with the maximum compression level.**
- **`message_thread_id`** (**`int | None`** ) (`optional`): **Unique identifier for the target message thread (topic) of a forum;
for forum supergroups and private chats of bots with forum topic mode enabled only**
- **`width`** (**`int | None`** ) (`optional`): **Width of the widget in logical pixels; omit if the widget must occupy the whole width
of the message bubble. The width is clamped by the app to the range from 200 to the maximum width
of the message bubble.**
- **`height`** (**`int | None`** ) (`optional`): **Height of the widget in logical pixels; omit if the height of the widget isn't fixed.
The height is clamped by the app to the range 50-600.**
- **`public_data`** (**`str | None`** ) (`optional`): **Public data of the widget, 0-1024 bytes, which will be available wherever the widget
is shown. If the widget is shared, then all messages with it will have the same public data.**
- **`chat_data`** (**`str | None`** ) (`optional`): **Data of the widget, which is specific to the message, 0-1024 bytes**
- **`caption`** (**`str | None`** ) (`optional`): **Widget caption, 0-1024 characters after entities parsing**
- **`parse_mode`** (**`Literal`** ) (`optional`): **Mode for parsing entities in the widget caption**
- **`caption_entities`** (**`MessageEntity] | None`** ) (`optional`): **A JSON-serialized list of special entities that appear in the caption;
can be specified instead of parse_mode**
- **`show_caption_above_media`** (**`bool | None`** ) (`optional`): **Pass True if the caption must be shown above the widget**
- **`allow_queries`** (**`bool | None`** ) (`optional`): **Pass True to allow the widget to send queries to the bot**
- **`is_shared`** (**`bool | None`** ) (`optional`): **Pass True to create a shared widget, which can be sent again using the method
sendSharedWidget**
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
await bot.send_widget(
    chat_id=your_chat_id_here,
    html=your_html_here
)
```

-🔋 **All Parameters**

```python
await bot.send_widget(
    chat_id=your_chat_id_here,
    html=your_html_here,
    message_thread_id=your_message_thread_id_here,
    width=your_width_here,
    height=your_height_here,
    public_data=your_public_data_here,
    chat_data=your_chat_data_here,
    caption=your_caption_here,
    parse_mode=your_parse_mode_here,
    caption_entities=your_caption_entities_here,
    show_caption_above_media=your_show_caption_above_media_here,
    allow_queries=your_allow_queries_here,
    is_shared=your_is_shared_here,
    disable_notification=your_disable_notification_here,
    protect_content=your_protect_content_here,
    allow_paid_broadcast=your_allow_paid_broadcast_here,
    message_effect_id=your_message_effect_id_here,
    reply_parameters=your_reply_parameters_here,
    reply_markup=your_reply_markup_here
)
```
