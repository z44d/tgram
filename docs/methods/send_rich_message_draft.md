#🔧 send_rich_message_draft

**Use this method to stream a partial rich message to a user while the message is being generated.**

##⚙️ Parameters

- **`chat_id`** (**`int`** ): **Unique identifier for the target private chat**
- **`draft_id`** (**`int`** ): **Unique identifier of the message draft; must be non-zero. Changes to drafts with the
same identifier are animated. Otherwise, the draft is replaced without animation.**
- **`rich_message`** (**[InputRichMessage](../types/InputRichMessage.md)** ): **The partial message to be streamed. Direct upload of new files and explicit
upload of files by a URL aren't supported.**
- **`message_thread_id`** (**`int | None`** ) (`optional`): **Unique identifier for the target message thread**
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
await bot.send_rich_message_draft(
    chat_id=your_chat_id_here,
    draft_id=your_draft_id_here,
    rich_message=your_rich_message_here
)
```

-🔋 **All Parameters**

```python
await bot.send_rich_message_draft(
    chat_id=your_chat_id_here,
    draft_id=your_draft_id_here,
    rich_message=your_rich_message_here,
    message_thread_id=your_message_thread_id_here,
    can_stop=your_can_stop_here,
    keep_on_stop=your_keep_on_stop_here
)
```
