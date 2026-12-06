#🔮 InlineQueryResultCachedPhoto

**Represents a link to a photo stored on the Telegram servers. By default, this photo will be sent by the user with an optional caption. Alternatively, you can use input_message_content to send a message with the specified content instead of the photo.**

##⚙️ Properties

- **`photo_file_id`** (**`str | None`** ): **A valid file identifier of the photo**
- **`title`** (**`str | None`** ): **Optional. Title for the result**
- **`description`** (**`str | None`** ): **Optional. Short description of the result**
- **`caption`** (**`str | None`** ): **Optional. Caption of the photo to be sent, 0-1024 characters after entities parsing**
- **`parse_mode`** (**`str | None`** ): **Optional. Mode for parsing entities in the photo caption. See formatting options for more
details.**
- **`caption_entities`** (**`MessageEntity'] | None`** ): **Optional. List of special entities that appear in the caption, which can be specified
instead of parse_mode**
- **`show_caption_above_media`** (**`bool | None`** ): **Optional. Pass True, if a caption is not required for the media**
- **`reply_markup`** (**[InlineKeyboardMarkup](InlineKeyboardMarkup.md)** ): **Optional. Inline keyboard attached to the message**
- **`input_message_content`** (**[InputMessageContent](InputMessageContent.md)** ): **Optional. Content of the message to be sent instead of the photo**
