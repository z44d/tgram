#🔮 StarTransaction

**Describes a Telegram Star transaction.**

##⚙️ Properties

- **`id`** (**`str | None`** ): **Unique identifier of the transaction. Coincides with the identifer of the original transaction for refund transactions. Coincides with SuccessfulPayment.telegram_payment_charge_id for successful incoming payments from users.**
- **`amount`** (**`int | None`** ): **Number of Telegram Stars transferred by the transaction**
- **`nanostar_amount`** (**`int | None`** ): **Optional. The number of 1/1000000000 shares of Telegram Stars transferred by the transaction; from 0 to 999999999**
- **`date`** (**`int | None`** ): **Date the transaction was created in Unix time**
- **`source`** (**`TransactionPartner`** ): **Optional. Source of an incoming transaction (e.g., a user purchasing goods or services, Fragment refunding a failed withdrawal). Only for incoming transactions**
- **`receiver`** (**`TransactionPartner`** ): **Optional. Receiver of an outgoing transaction (e.g., a user for a purchase refund, Fragment for a withdrawal). Only for outgoing transactions**
