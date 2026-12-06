#🔮 InputWidgetMessageContent

**Represents the content of a message with an HTML widget to be sent as the result of an inline query.**

##⚙️ Properties

- **`html`** (**`str | None`** ): **HTML code of the widget, 1-32768 bytes. The code must not exceed 4096 bytes when compressed
by zlib with the maximum compression level.**
- **`width`** (**`int | None`** ): **Optional. Width of the widget in logical pixels; omit if the widget must occupy the whole
width of the message bubble. The width is clamped by the app to the range from 200 to the maximum
width of the message bubble.**
- **`height`** (**`int | None`** ): **Optional. Height of the widget in logical pixels; omit if the height of the widget isn't
fixed. The height is clamped by the app to the range 50-600.**
- **`public_data`** (**`str | None`** ): **Optional. Public data of the widget, 0-1024 bytes, which will be available wherever
the widget is shown. If the widget is shared, then all messages with it will have the same public data.**
- **`chat_data`** (**`str | None`** ): **Optional. Data of the widget, which is specific to the message, 0-1024 bytes**
- **`caption`** (**`str | None`** ): **Optional. Widget caption, 0-1024 characters after entities parsing**
- **`parse_mode`** (**`str | None`** ): **Optional. Mode for parsing entities in the widget caption**
- **`caption_entities`** (**`MessageEntity'] | None`** ): **Optional. List of special entities that appear in the caption; can be specified
instead of parse_mode**
- **`show_caption_above_media`** (**`bool | None`** ): **Optional. Pass True if the caption must be shown above the widget**
- **`allow_queries`** (**`bool | None`** ): **Optional. Pass True to allow the widget to send queries to the bot**
- **`is_shared`** (**`bool | None`** ): **Optional. Pass True to create a shared widget. Each message sent from the result creates
a separate shared widget, whose identifier is received by the bot only in the field widget_id of queries
from the widget. To send an existing shared widget in response to an inline query, use
InputSharedWidgetMessageContent instead.**
