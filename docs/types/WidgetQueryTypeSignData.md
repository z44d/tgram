#🔮 WidgetQueryTypeSignData

**The query contains data signed by a TON wallet of the user who sent the query. The data is signed for**

##⚙️ Properties

- **`type`** (**`str | None`** ): **Type of the query, always “sign_data”**
- **`wallet`** (**[WidgetQueryWallet](WidgetQueryWallet.md)** ): **The wallet that signed the data**
- **`sign_data`** (**`str | None`** ): **JSON-serialized signed data**
