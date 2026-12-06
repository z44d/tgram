#🔮 InlineQueryResultVenue

**Represents a venue. By default, the venue will be sent by the user. Alternatively, you can use input_message_content to send a message with the specified content instead of the venue.**

##⚙️ Properties

- **`latitude`** (**`float | None`** ): **Latitude of the venue location in degrees**
- **`longitude`** (**`float | None`** ): **Longitude of the venue location in degrees**
- **`title`** (**`str | None`** ): **Title of the venue**
- **`address`** (**`str | None`** ): **Address of the venue**
- **`foursquare_id`** (**`str | None`** ): **Optional. Foursquare identifier of the venue if known**
- **`foursquare_type`** (**`str | None`** ): **Optional. Foursquare type of the venue, if known. (For example,
“arts_entertainment/default”, “arts_entertainment/aquarium” or “food/icecream”.)**
- **`google_place_id`** (**`str | None`** ): **Optional. Google Places identifier of the venue**
- **`google_place_type`** (**`str | None`** ): **Optional. Google Places type of the venue. (See supported types.)**
- **`reply_markup`** (**[InlineKeyboardMarkup](InlineKeyboardMarkup.md)** ): **Optional. Inline keyboard attached to the message**
- **`input_message_content`** (**[InputMessageContent](InputMessageContent.md)** ): **Optional. Content of the message to be sent instead of the venue**
- **`thumbnail_url`** (**`str | None`** ): **Optional. Url of the thumbnail for the result**
- **`thumbnail_width`** (**`int | None`** ): **Optional. Thumbnail width**
- **`thumbnail_height`** (**`int | None`** ): **Optional. Thumbnail height**
