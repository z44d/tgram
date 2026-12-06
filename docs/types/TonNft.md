#🔮 TonNft

**This object represents an NFT in the TON blockchain.**

##⚙️ Properties

- **`address`** (**`str | None`** ): **Address of the NFT**
- **`collection_address`** (**`str | None`** ): **Optional. Address of the collection to which the NFT belongs; omitted if unknown**
- **`index`** (**`str | None`** ): **Index of the NFT among all NFTs from the collection as a decimal number**
- **`name`** (**`str | None`** ): **Name of the NFT**
- **`description`** (**`str | None`** ): **Description of the NFT**
- **`attributes`** (**`TonNftAttribute'] | None`** ): **Optional. Attributes of the NFT**
- **`gift`** (**[UniqueGift](UniqueGift.md)** ): **Optional. The unique gift corresponding to the NFT**
