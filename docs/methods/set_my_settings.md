#🔧 set_my_settings

**Use this method to change the settings of the bot. Settings that aren't specified remain unchanged.**

##⚙️ Parameters

- **`supports_inline_queries`** (**`bool | None`** ) (`optional`): **Pass True to enable inline mode for the bot or False to disable it**
- **`inline_query_placeholder`** (**`str | None`** ) (`optional`): **New placeholder for inline queries, which is shown in the input field after
the bot's username. Pass an empty string to use the default placeholder.**
- **`needs_inline_query_location`** (**`bool | None`** ) (`optional`): **Pass True to request the location of the user with every inline query to
the bot or False to stop requesting it**
- **`inline_feedback_share_denominator`** (**`int | None`** ) (`optional`): **Denominator of the share of chosen inline results received by the
bot; the bot receives 1 out of inline_feedback_share_denominator chosen results. Must be one of 1, 10, 100,
or 1000. Pass 0 to stop receiving chosen inline results.**
- **`can_join_groups`** (**`bool | None`** ) (`optional`): **Pass True to allow adding the bot to groups or False to disallow it**
- **`can_read_all_group_messages`** (**`bool | None`** ) (`optional`): **Pass True to disable privacy mode for the bot or False to enable it**
- **`can_connect_to_business`** (**`bool | None`** ) (`optional`): **Pass True to allow connecting the bot to user accounts to manage them or False
to disallow it**
- **`can_manage_bots`** (**`bool | None`** ) (`optional`): **Pass True to allow creating other bots that will be controlled by the bot or False to
disallow it**
- **`supports_guest_queries`** (**`bool | None`** ) (`optional`): **Pass True to allow guest queries to the bot from chats it isn't a member of or
False to disallow them**
- **`supports_join_request_queries`** (**`bool | None`** ) (`optional`): **Pass True to allow assigning the bot to process join request queries or
False to disallow it**
- **`has_topics_enabled`** (**`bool | None`** ) (`optional`): **Pass True to enable forum topic mode in private chats with the bot or False to
disable it**
- **`allows_users_to_create_topics`** (**`bool | None`** ) (`optional`): **Pass True to allow users to create and delete topics in private chats
with the bot or False to disallow it**
- **`has_topic_sidebar`** (**`bool | None`** ) (`optional`): **Pass True to show topics in private chats with the bot in a sidebar or False to stop
showing them in a sidebar**
- **`can_communicate_with_bots`** (**`bool | None`** ) (`optional`): **Pass True to allow the bot to communicate with other bots in groups, private
chats, and through business accounts or False to disallow it**
- **`callback_query_mode`** (**`Literal`** ) (`optional`): **Mode in which the bot receives callback queries from buttons in messages sent by
the bot. Must be one of “default” (the field message is always used and contains an InaccessibleMessage if
the message is inaccessible to the bot), “auto” (the field inline_message_id is used instead of the field
message if the message is inaccessible to the bot; the field message can still contain an inaccessible
message if the message has just been deleted), or “inline” (the field inline_message_id is always used
instead of the field message).**

##📲 Returns

#### `bool`

##📀 Examples


-🔋 **All Parameters**

```python
await bot.set_my_settings(
    supports_inline_queries=your_supports_inline_queries_here,
    inline_query_placeholder=your_inline_query_placeholder_here,
    needs_inline_query_location=your_needs_inline_query_location_here,
    inline_feedback_share_denominator=your_inline_feedback_share_denominator_here,
    can_join_groups=your_can_join_groups_here,
    can_read_all_group_messages=your_can_read_all_group_messages_here,
    can_connect_to_business=your_can_connect_to_business_here,
    can_manage_bots=your_can_manage_bots_here,
    supports_guest_queries=your_supports_guest_queries_here,
    supports_join_request_queries=your_supports_join_request_queries_here,
    has_topics_enabled=your_has_topics_enabled_here,
    allows_users_to_create_topics=your_allows_users_to_create_topics_here,
    has_topic_sidebar=your_has_topic_sidebar_here,
    can_communicate_with_bots=your_can_communicate_with_bots_here,
    callback_query_mode=your_callback_query_mode_here
)
```
