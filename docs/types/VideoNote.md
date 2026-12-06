#🔮 VideoNote

**This object represents a video message (available in Telegram apps as of v.4.0).**

##⚙️ Properties

- **`file_id`** (**`str | None`** ): **Identifier for this file, which can be used to download or reuse the file**
- **`file_unique_id`** (**`str | None`** ): **Unique identifier for this file, which is supposed to be the same over time and for different
bots. Can't be used to download or reuse the file.**
- **`length`** (**`int | None`** ): **Video width and height (diameter of the video message) as defined by sender**
- **`duration`** (**`int | None`** ): **Duration of the video in seconds as defined by sender**
- **`thumbnail`** (**[PhotoSize](PhotoSize.md)** ): **Optional. Video thumbnail**
- **`file_size`** (**`int | None`** ): **Optional. File size in bytes**
