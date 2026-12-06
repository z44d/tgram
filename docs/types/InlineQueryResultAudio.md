#🔮 InlineQueryResultAudio

**Represents a link to an MP3 audio file. By default, this audio file will be sent by the user. Alternatively, you can use input_message_content to send a message with the specified content instead of the audio.**

##⚙️ Properties

- **`audio_url`** (**`str | None`** ): **A valid URL for the audio file**
- **`title`** (**`str | None`** ): **Title**
- **`caption`** (**`str | None`** ): **Optional. Caption, 0-1024 characters after entities parsing**
- **`parse_mode`** (**`str | None`** ): **Optional. Mode for parsing entities in the audio caption. See formatting options for more
details.**
- **`caption_entities`** (**`MessageEntity'] | None`** ): **Optional. List of special entities that appear in the caption, which can be specified
instead of parse_mode**
- **`performer`** (**`str | None`** ): **Optional. Performer**
- **`audio_duration`** (**`int | None`** ): **Optional. Audio duration in seconds**
- **`reply_markup`** (**[InlineKeyboardMarkup](InlineKeyboardMarkup.md)** ): **Optional. Inline keyboard attached to the message**
- **`input_message_content`** (**[InputMessageContent](InputMessageContent.md)** ): **Optional. Content of the message to be sent instead of the audio**
