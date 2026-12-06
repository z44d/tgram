#🔮 ChatInviteLink

**Represents an invite link for a chat.**

##⚙️ Properties

- **`invite_link`** (**`str | None`** ): **The invite link. If the link was created by another chat administrator, then the second part of
the link will be replaced with “…”.**
- **`creator`** (**[User](User.md)** ): **Creator of the link**
- **`creates_join_request`** (**`bool | None`** ): **True, if users joining the chat via the link need to be approved by chat administrators**
- **`is_primary`** (**`bool | None`** ): **True, if the link is primary**
- **`is_revoked`** (**`bool | None`** ): **True, if the link is revoked**
- **`name`** (**`str | None`** ): **Optional. Invite link name**
- **`expire_date`** (**`int | None`** ): **Optional. Point in time (Unix timestamp) when the link will expire or has been expired**
- **`member_limit`** (**`int | None`** ): **Optional. The maximum number of users that can be members of the chat simultaneously after
joining the chat via this invite link; 1-99999**
- **`pending_join_request_count`** (**`int | None`** ): **Optional. Number of pending join requests created using this link**
