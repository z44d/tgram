#🔮 WriteAccessAllowed

**This object represents a service message about a user allowing a bot to write**

##⚙️ Properties

- **`from_request`** (**`bool | None`** ): **Optional. True, if the access was granted after the user accepted an
explicit request from a Web App sent by the method requestWriteAccess**
- **`web_app_name`** (**`str | None`** ): **Optional. Name of the Web App which was launched from a link**
- **`from_attachment_menu`** (**`bool | None`** ): **Optional. True, if the access was granted when the bot was added to the attachment or side menu**
- **`inviter`** (**[User](User.md)** ): **Optional. The owner of the bot, if the access was granted when the owner invited the user to the
private chat with the bot. Bot owners can invite up to 10 users at once by pressing the link
https://t.me/botinvite/<bot_username>.**
