#🔮 ChatMemberRestricted

**Represents a chat member that is under certain restrictions in the chat. Supergroups only.**

##⚙️ Properties

- **`status`** (**`ChatMemberStatus`** ): **The member's status in the chat, always “restricted”**
- **`user`** (**[User](User.md)** ): **Information about the user**
- **`is_member`** (**`bool | None`** ): **True, if the user is a member of the chat at the moment of the request**
- **`can_send_messages`** (**`bool | None`** ): **True, if the user is allowed to send text messages, contacts, locations and venues**
- **`can_send_audios`** (**`bool | None`** ): **True, if the user is allowed to send audios**
- **`can_send_documents`** (**`bool | None`** ): **True, if the user is allowed to send documents**
- **`can_send_photos`** (**`bool | None`** ): **True, if the user is allowed to send photos**
- **`can_send_videos`** (**`bool | None`** ): **True, if the user is allowed to send videos**
- **`can_send_video_notes`** (**`bool | None`** ): **True, if the user is allowed to send video notes**
- **`can_send_voice_notes`** (**`bool | None`** ): **True, if the user is allowed to send voice notes**
- **`can_send_polls`** (**`bool | None`** ): **True, if the user is allowed to send polls**
- **`can_send_other_messages`** (**`bool | None`** ): **True, if the user is allowed to send animations, games, stickers, widgets and
use inline bots**
- **`can_add_web_page_previews`** (**`bool | None`** ): **True, if the user is allowed to add web page previews to their messages**
- **`can_react_to_messages`** (**`bool | None`** ): **True, if the user is allowed to react to messages**
- **`can_change_info`** (**`bool | None`** ): **True, if the user is allowed to change the chat title, photo and other settings**
- **`can_invite_users`** (**`bool | None`** ): **True, if the user is allowed to invite new users to the chat**
- **`can_pin_messages`** (**`bool | None`** ): **True, if the user is allowed to pin messages**
- **`can_manage_topics`** (**`bool | None`** ): **True, if the user is allowed to create forum topics**
- **`can_edit_tag`** (**`bool | None`** ): **True, if the user is allowed to edit their profile tag**
- **`until_date`** (**`int | None`** ): **Date when restrictions will be lifted for this user; unix time. If 0, then the user is restricted
forever**
- **`tag`** (**`str | None`** ): **Optional. User's profile tag in the chat**
