#🔮 InlineQueryResultCachedAudio

**Represents a link to an MP3 audio file stored on the Telegram servers. By default, this audio file will be sent by the user. Alternatively, you can use input_message_content to send a message with the specified content instead of the audio.**

##⚙️ Properties

- **`audio_file_id`** (**`str | None`** ): **A valid file identifier for the audio file**
- **`caption`** (**`str | None`** ): **Optional. Caption, 0-1024 characters after entities parsing**
- **`parse_mode`** (**`str | None`** ): **Optional. Mode for parsing entities in the audio caption. See formatting options for more
details.**
- **`caption_entities`** (**`MessageEntity'] | None`** ): **Optional. List of special entities that appear in the caption, which can be specified
instead of parse_mode**
- **`reply_markup`** (**[InlineKeyboardMarkup](InlineKeyboardMarkup.md)** ): **Optional. Inline keyboard attached to the message**
- **`input_message_content`** (**[InputMessageContent](InputMessageContent.md)** ): **Optional. Content of the message to be sent instead of the audio**
