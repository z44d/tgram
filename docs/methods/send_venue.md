#🔧 send_venue

**Use this method to send information about a venue. On success, the sent Message is returned.**

##⚙️ Parameters

- **`chat_id`** (**`int | str | None`** ) (`optional`): **Unique identifier for the target chat or username of the target channel; required unless the message is sent as an ephemeral reply to a callback query**
- **`latitude`** (**`float | None`** ) (`optional`): **Latitude of the venue**
- **`longitude`** (**`float | None`** ) (`optional`): **Longitude of the venue**
- **`title`** (**`str | None`** ) (`optional`): **Name of the venue**
- **`address`** (**`str | None`** ) (`optional`): **Address of the venue**
- **`business_connection_id`** (**`str | None`** ) (`optional`): **Identifier of a business connection, in which the message will be sent**
- **`message_thread_id`** (**`int | None`** ) (`optional`): **The thread to which the message will be sent**
- **`foursquare_id`** (**`str | None`** ) (`optional`): **Foursquare identifier of the venue**
- **`foursquare_type`** (**`str | None`** ) (`optional`): **Foursquare type of the venue, if known. (For example, “arts_entertainment/default”,
“arts_entertainment/aquarium” or “food/icecream”.)**
- **`google_place_id`** (**`str | None`** ) (`optional`): **Google Places identifier of the venue**
- **`google_place_type`** (**`str | None`** ) (`optional`): **Google Places type of the venue.**
- **`disable_notification`** (**`bool | None`** ) (`optional`): **Sends the message silently. Users will receive a notification with no sound.**
- **`protect_content`** (**`bool | None`** ) (`optional`): **Protects the contents of the sent message from forwarding and saving**
- **`message_effect_id`** (**`str | None`** ) (`optional`): **Unique identifier of the message effect**
- **`reply_parameters`** (**`ReplyParameters | None`** ) (`optional`): **Reply parameters.**
- **`reply_markup`** (**[ForceReply](../types/ForceReply.md)** ) (`optional`): **Additional interface options. A JSON-serialized object for an inline keyboard,
custom reply keyboard, instructions to remove reply keyboard or to force a reply from the user.**
- **`allow_paid_broadcast`** (**`bool | None`** ) (`optional`): **Pass True to allow up to 1000 messages per second, ignoring broadcasting limits for a fee of 0.1 Telegram Stars per message.
The relevant Stars will be withdrawn from the bot's balance**
- **`direct_messages_topic_id`** (**`int | None`** ) (`optional`): **Identifier of the direct messages topic to which the message will be sent; required if the message is sent to a direct messages chat**
- **`suggested_post_parameters`** (**`SuggestedPostParameters | None`** ) (`optional`): **A JSON-serialized object containing the parameters of the suggested post to send; for direct messages chats only. If the message is sent as a reply to another suggested post, then that suggested post is automatically declined.**
- **`ephemeral_message_parameters`** (**`EphemeralMessageParameters | None`** ) (`optional`): **A JSON-serialized object containing the parameters of the ephemeral message to send**

##📲 Returns

#### [Message](../types/Message.md)

##📀 Examples


-🔋 **All Parameters**

```python
await bot.send_venue(
    chat_id=your_chat_id_here,
    latitude=your_latitude_here,
    longitude=your_longitude_here,
    title=your_title_here,
    address=your_address_here,
    business_connection_id=your_business_connection_id_here,
    message_thread_id=your_message_thread_id_here,
    foursquare_id=your_foursquare_id_here,
    foursquare_type=your_foursquare_type_here,
    google_place_id=your_google_place_id_here,
    google_place_type=your_google_place_type_here,
    disable_notification=your_disable_notification_here,
    protect_content=your_protect_content_here,
    message_effect_id=your_message_effect_id_here,
    reply_parameters=your_reply_parameters_here,
    reply_markup=your_reply_markup_here,
    allow_paid_broadcast=your_allow_paid_broadcast_here,
    direct_messages_topic_id=your_direct_messages_topic_id_here,
    suggested_post_parameters=your_suggested_post_parameters_here,
    ephemeral_message_parameters=your_ephemeral_message_parameters_here
)
```
