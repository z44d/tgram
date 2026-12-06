#🔧 verify_chat

**Verifies a chat on behalf of the organization which is represented by the bot. Returns True on success.**

##⚙️ Parameters

- **`chat_id`** (**`str | int`** ): **Unique identifier for the target chat or username of the target channel (in the format @channelusername)**
- **`custom_description`** (**`str | None`** ) (`optional`): **Custom description for the verification; 0-70 characters.
Must be empty if the organization isn't allowed to provide a custom verification description.**
- **`custom_description_parse_mode`** (**`Literal`** ) (`optional`): **Mode for parsing entities in the custom description.
Only “text_link” entities are supported.**
- **`custom_description_entities`** (**`MessageEntity] | None`** ) (`optional`): **A JSON-serialized list of special entities that appear in the custom
description, which can be specified instead of custom_description_parse_mode.
Only “text_link” entities are supported.**

##📲 Returns

#### `bool`

##📀 Examples

-🪫 **Required Parameters**

```python
await bot.verify_chat(
    chat_id=your_chat_id_here
)
```

-🔋 **All Parameters**

```python
await bot.verify_chat(
    chat_id=your_chat_id_here,
    custom_description=your_custom_description_here,
    custom_description_parse_mode=your_custom_description_parse_mode_here,
    custom_description_entities=your_custom_description_entities_here
)
```
