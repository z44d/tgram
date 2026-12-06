#🔮 KeyboardButtonRequestUsers

**This object defines the criteria used to request a suitable user.**

##⚙️ Properties

- **`user_is_bot`** (**`bool | None`** ): **Optional. Pass True to request a bot, pass False to request a regular user.
If not specified, no additional restrictions are applied.**
- **`user_is_premium`** (**`bool | None`** ): **Optional. Pass True to request a premium user, pass False to request a non-premium user.
If not specified, no additional restrictions are applied.**
- **`max_quantity`** (**`int | None`** ): **Optional. The maximum number of users to be selected; 1-10. Defaults to 1.**
- **`request_name`** (**`bool | None`** ): **Optional. Request name**
- **`request_username`** (**`bool | None`** ): **Optional. Request username**
- **`request_photo`** (**`bool | None`** ): **Optional. Request photo**
