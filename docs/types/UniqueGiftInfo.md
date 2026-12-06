#🔮 UniqueGiftInfo

**Describes a service message about a unique gift that was sent or received.**

##⚙️ Properties

- **`gift`** (**[UniqueGift](UniqueGift.md)** ): **Information about the gift**
- **`origin`** (**`str | None`** ): **Origin of the gift. Currently, either “upgrade” for gifts upgraded from regular gifts, “transfer” for gifts transferred from other users or channels, or “resale” for gifts bought from other users**
- **`text`** (**`str | None`** ): **Optional. Text of the message that was added to the gift**
- **`entities`** (**`MessageEntity] | None`** ): **Optional. Special entities that appear in the text**
- **`is_private`** (**`bool | None`** ): **Optional. True, if the sender and gift text are shown only to the gift receiver; otherwise, everyone will be able to see them**
- **`last_resale_currency`** (**`str | None`** )
- **`last_resale_amount`** (**`int | None`** )
- **`owned_gift_id`** (**`str | None`** ): **Optional. Unique identifier of the received gift for the bot; only present for gifts received on behalf of business accounts**
- **`transfer_star_count`** (**`int | None`** ): **Optional. Number of Telegram Stars that must be paid to transfer the gift; omitted if the bot cannot transfer the gift**
- **`next_transfer_date`** (**`int | None`** )
