#🔮 SharedWidgetQuery

**This object represents an incoming query from a forwarded message with a shared widget created by the bot.**

##⚙️ Properties

- **`id`** (**`str | None`** ): **Unique identifier for this query**
- **`from_user`** (**[User](User.md)** ): **Sender**
- **`type`** (**`WidgetQueryType`** ): **Type of the query**
- **`data`** (**`str | None`** ): **Data of the query, 1-64 bytes**
- **`widget_id`** (**`str | None`** ): **Unique identifier of the shared widget, which sent the query**
