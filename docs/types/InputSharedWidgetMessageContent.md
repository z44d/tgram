#🔮 InputSharedWidgetMessageContent

**Represents the content of a message with a shared widget to be sent as the result of an inline query.**

##⚙️ Properties

- **`widget_id`** (**`str | None`** ): **Unique identifier of the shared widget created by the bot**
- **`chat_data`** (**`str | None`** ): **Optional. Data of the widget, which is specific to the message, 0-1024 bytes**
- **`caption`** (**`str | None`** ): **Optional. Widget caption, 0-1024 characters after entities parsing**
- **`parse_mode`** (**`str | None`** ): **Optional. Mode for parsing entities in the widget caption**
- **`caption_entities`** (**`MessageEntity'] | None`** ): **Optional. List of special entities that appear in the caption; can be specified
instead of parse_mode**
- **`show_caption_above_media`** (**`bool | None`** ): **Optional. Pass True if the caption must be shown above the widget**
