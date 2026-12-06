#🔮 ProximityAlertTriggered

**This object represents the content of a service message, sent whenever a user in the chat triggers a proximity alert set by another user.**

##⚙️ Properties

- **`traveler`** (**[User](User.md)** ): **User that triggered the alert**
- **`watcher`** (**[User](User.md)** ): **User that set the alert**
- **`distance`** (**`int | None`** ): **The distance between the users**
