#🔧 send_message_draft

**Use this method to stream a partial message to a user while the message is being generated.**

##⚙️ Parameters

- **`chat_id`** (**`int`** ): **Unique identifier for the target private chat**
- **`draft_id`** (**`int`** ): **Unique identifier of the message draft; must be non-zero. Changes to drafts with the
same identifier are animated. Otherwise, the draft is replaced without animation.**
- **`message_thread_id`** (**`int | None`** ) (`optional`): **Unique identifier for the target message thread**
- **`text`** (**`str | None`** ) (`optional`): **Text of the message to be sent, 0-4096 characters after entities parsing.
Pass an empty text to show a "Thinking…" placeholder.**
- **`parse_mode`** (**`Literal`** ) (`optional`): **Mode for parsing entities in the message text**
- **`entities`** (**`MessageEntity] | None`** ) (`optional`): **A JSON-serialized list of special entities that appear in message text; can be
specified instead of parse_mode**
- **`can_stop`** (**`bool | None`** ) (`optional`): **Pass True to show the user a button to stop further drafts. The bot will receive an
Update "stopped_message_generation" if the user presses the button.**
- **`keep_on_stop`** (**`bool | None`** ) (`optional`): **Pass True to keep the draft in the chat when the button is pressed. The draft will
still disappear after a short time or if the bot sends a message. To fully preserve the partial draft,
the bot should send it as a new message.**

##📲 Returns

#### `bool`

##📀 Examples

-🪫 **Required Parameters**

```python
await bot.send_message_draft(
    chat_id=your_chat_id_here,
    draft_id=your_draft_id_here
)
```

-🔋 **All Parameters**

```python
await bot.send_message_draft(
    chat_id=your_chat_id_here,
    draft_id=your_draft_id_here,
    message_thread_id=your_message_thread_id_here,
    text=your_text_here,
    parse_mode=your_parse_mode_here,
    entities=your_entities_here,
    can_stop=your_can_stop_here,
    keep_on_stop=your_keep_on_stop_here
)
```
