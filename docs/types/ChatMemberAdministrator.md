#🔮 ChatMemberAdministrator

**Represents a chat member that has some additional privileges.**

##⚙️ Properties

- **`status`** (**`ChatMemberStatus`** ): **The member's status in the chat, always “administrator”**
- **`user`** (**[User](User.md)** ): **Information about the user**
- **`can_be_edited`** (**`bool | None`** ): **True, if the bot is allowed to edit administrator privileges of that user**
- **`is_anonymous`** (**`bool | None`** ): **True, if the user's presence in the chat is hidden**
- **`can_manage_chat`** (**`bool | None`** ): **True, if the administrator can access the chat event log, chat statistics, message
statistics in channels, see channel members, see anonymous administrators in supergroups and ignore slow mode.
Implied by any other administrator privilege**
- **`can_delete_messages`** (**`bool | None`** ): **True, if the administrator can delete messages of other users**
- **`can_manage_video_chats`** (**`bool | None`** ): **True, if the administrator can manage video chats**
- **`can_restrict_members`** (**`bool | None`** ): **True, if the administrator can restrict, ban or unban chat members**
- **`can_promote_members`** (**`bool | None`** ): **True, if the administrator can add new administrators with a subset of their own
privileges or demote administrators that he has promoted, directly or indirectly (promoted by administrators that
were appointed by the user)**
- **`can_change_info`** (**`bool | None`** ): **True, if the user is allowed to change the chat title, photo and other settings**
- **`can_invite_users`** (**`bool | None`** ): **True, if the user is allowed to invite new users to the chat**
- **`can_post_stories`** (**`bool | None`** ): **Optional. True, if the administrator can post channel stories**
- **`can_edit_stories`** (**`bool | None`** ): **Optional. True, if the administrator can edit stories**
- **`can_delete_stories`** (**`bool | None`** ): **Optional. True, if the administrator can delete stories of other users**
- **`can_post_messages`** (**`bool | None`** ): **Optional. True, if the administrator can post in the channel; channels only**
- **`can_edit_messages`** (**`bool | None`** ): **Optional. True, if the administrator can edit messages of other users and can pin
messages; channels only**
- **`can_pin_messages`** (**`bool | None`** ): **Optional. True, if the user is allowed to pin messages; groups and supergroups only**
- **`can_manage_topics`** (**`bool | None`** ): **Optional. True, if the user is allowed to create, rename, close, and reopen forum topics;
supergroups only**
- **`can_manage_tags`** (**`bool | None`** ): **Optional. True, if the administrator is allowed to manage profile tags**
- **`can_send_welcome_messages`** (**`bool | None`** ): **True, if the administrator can manage chat welcome messages or directly
send them in the case of bots**
- **`custom_title`** (**`str | None`** ): **Optional. Custom title for this user**
