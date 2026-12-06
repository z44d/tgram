#🔮 WidgetQueryWallet

**This object describes a TON wallet of the user, which is used in a query from a widget.**

##⚙️ Properties

- **`address`** (**`str | None`** ): **Address of the wallet**
- **`amount`** (**`str | None`** ): **Balance of the wallet, in the smallest units of the cryptocurrency, as a decimal number**
- **`public_key`** (**`str | None`** ): **Optional. Hex-encoded public key of the wallet; omitted if unknown**
- **`state_init`** (**`str | None`** ): **Optional. Base64-encoded serialized StateInit of the wallet contract;
omitted if and only if public_key is omitted**
