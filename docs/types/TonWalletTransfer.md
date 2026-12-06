#🔮 TonWalletTransfer

**Describes a service message about a transfer with a TON wallet.**

##⚙️ Properties

- **`transaction_id`** (**`str | None`** ): **Unique identifier of the transaction; may be empty if the transfer hasn't been sent yet**
- **`peer_address`** (**`str | None`** ): **Address of the transfer peer in the TON blockchain**
- **`amount`** (**`str | None`** ): **The amount of transferred cryptocurrency, in the smallest units of the cryptocurrency, as a decimal
number; negative for outgoing transfers**
- **`comment`** (**`str | None`** ): **Optional. Comment added to the transfer; omitted if the comment is encrypted**
