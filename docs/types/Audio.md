#🔮 Audio

**This object represents an audio file to be treated as music by the Telegram clients.**

##⚙️ Properties

- **`file_id`** (**`str | None`** ): **Identifier for this file, which can be used to download or reuse the file**
- **`file_unique_id`** (**`str | None`** ): **Unique identifier for this file, which is supposed to be the same over time and for different
bots. Can't be used to download or reuse the file.**
- **`duration`** (**`int | None`** ): **Duration of the audio in seconds as defined by sender**
- **`performer`** (**`str | None`** ): **Optional. Performer of the audio as defined by sender or by audio tags**
- **`title`** (**`str | None`** ): **Optional. Title of the audio as defined by sender or by audio tags**
- **`file_name`** (**`str | None`** ): **Optional. Original filename as defined by sender**
- **`mime_type`** (**`str | None`** ): **Optional. MIME type of the file as defined by sender**
- **`file_size`** (**`int | None`** ): **Optional. File size in bytes. It can be bigger than 2^31 and some programming languages may have
difficulty/silent defects in interpreting it. But it has at most 52 significant bits, so a signed 64-bit integer or
double-precision float type are safe for storing this value.**
- **`thumbnail`** (**[PhotoSize](PhotoSize.md)** ): **Optional. Thumbnail of the album cover to which the music file belongs**
