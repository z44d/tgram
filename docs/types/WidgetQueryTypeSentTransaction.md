#🔮 WidgetQueryTypeSentTransaction

**The query notifies the bot about a transaction sent from a TON wallet of the user who sent the query.**

##⚙️ Properties

- **`type`** (**`str | None`** ): **Type of the query, always “sent_transaction”**
- **`wallet`** (**[WidgetQueryWallet](WidgetQueryWallet.md)** ): **The wallet from which the transaction was sent**
- **`msg_hash`** (**`str | None`** ): **Value of msg_hash of the transaction**
