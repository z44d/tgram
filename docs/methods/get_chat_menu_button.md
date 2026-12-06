#🔧 get_chat_menu_button

**Use this method to get the current value of the bot's menu button**

##⚙️ Parameters

- **`chat_id`** (**`int | None`** ) (`optional`): **Unique identifier for the target private chat.
If not specified, default bot's menu button will be returned.**

##📲 Returns

#### [MenuButton](../types/MenuButton.md)

##📀 Examples


-🔋 **All Parameters**

```python
await bot.get_chat_menu_button(
    chat_id=your_chat_id_here
)
```
