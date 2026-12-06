#🔮 OwnedGifts

**Contains the list of gifts received and owned by a user or a chat.**

##⚙️ Properties

- **`total_count`** (**`int | None`** ): **The total number of gifts owned by the user or the chat**
- **`gifts`** (**`Union[ForwardRef('OwnedGiftRegular')` or `ForwardRef('OwnedGiftUnique')]] | None`** ): **The list of gifts**
- **`next_offset`** (**`str | None`** ): **Optional. Offset for the next request. If empty, then there are no more results**
