#🔮 Video

**This object represents a video file.**

##⚙️ Properties

- **`file_id`** (**`str | None`** ): **Identifier for this file, which can be used to download or reuse the file**
- **`file_unique_id`** (**`str | None`** ): **Unique identifier for this file, which is supposed to be the same over time and for different
bots. Can't be used to download or reuse the file.**
- **`width`** (**`int | None`** ): **Video width as defined by sender**
- **`height`** (**`int | None`** ): **Video height as defined by sender**
- **`duration`** (**`int | None`** ): **Duration of the video in seconds as defined by sender**
- **`thumbnail`** (**[PhotoSize](PhotoSize.md)** ): **Optional. Video thumbnail**
- **`cover`** (**`PhotoSize'] | None`** ): **Optional. Video thumbnail**
- **`start_timestamp`** (**`int | None`** ): **Optional. Timestamp in seconds from which the video will play in the message**
- **`file_name`** (**`str | None`** ): **Optional. Original filename as defined by sender**
- **`mime_type`** (**`str | None`** ): **Optional. MIME type of the file as defined by sender**
- **`file_size`** (**`int | None`** ): **Optional. File size in bytes. It can be bigger than 2^31 and some programming languages may have
difficulty/silent defects in interpreting it. But it has at most 52 significant bits, so a signed 64-bit integer or
double-precision float type are safe for storing this value.**
- **`qualities`** (**`VideoQuality'] | None`** ): **Optional. List of available qualities of the video**
