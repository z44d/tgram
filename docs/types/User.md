#🔮 User

**This object represents a Telegram user or bot.**

##⚙️ Properties

- **`id`** (**`int | None`** ): **Unique identifier for this user or bot. This number may have more than 32 significant bits and some
programming languages may have difficulty/silent defects in interpreting it. But it has at most 52 significant
bits, so a 64-bit integer or double-precision float type are safe for storing this identifier.**
- **`is_bot`** (**`bool | None`** ): **True, if this user is a bot**
- **`first_name`** (**`str | None`** ): **User's or bot's first name**
- **`last_name`** (**`str | None`** ): **Optional. User's or bot's last name**
- **`username`** (**`str | None`** ): **Optional. User's or bot's username**
- **`language_code`** (**`str | None`** ): **Optional. IETF language tag of the user's language**
- **`is_premium`** (**`bool | None`** ): **Optional. :obj:`bool`, if this user is a Telegram Premium user**
- **`added_to_attachment_menu`** (**`bool | None`** ): **Optional. :obj:`bool`, if this user added the bot to the attachment menu**
