#🔮 InlineQueryResultVoice

**Represents a link to a voice recording in an .OGG container encoded with OPUS. By default, this voice recording will be sent by the user. Alternatively, you can use input_message_content to send a message with the specified content instead of the the voice message.**

##⚙️ Properties

- **`voice_url`** (**`str | None`** ): **A valid URL for the voice recording**
- **`title`** (**`str | None`** ): **Recording title**
- **`caption`** (**`str | None`** ): **Optional. Caption, 0-1024 characters after entities parsing**
- **`parse_mode`** (**`str | None`** ): **Optional. Mode for parsing entities in the voice message caption. See formatting options for
more details.**
- **`caption_entities`** (**`MessageEntity'] | None`** ): **Optional. List of special entities that appear in the caption, which can be specified
instead of parse_mode**
- **`voice_duration`** (**`int | None`** ): **Optional. Recording duration in seconds**
- **`reply_markup`** (**[InlineKeyboardMarkup](InlineKeyboardMarkup.md)** ): **Optional. Inline keyboard attached to the message**
- **`input_message_content`** (**[InputMessageContent](InputMessageContent.md)** ): **Optional. Content of the message to be sent instead of the voice recording**
