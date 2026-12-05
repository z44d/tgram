from typing import Optional

import tgram

from .type_ import Type_


class TonNft(Type_):
    """
    This object represents an NFT in the TON blockchain.

    Telegram documentation: https://core.telegram.org/bots/api#tonnft

    :param address: Address of the NFT
    :type address: :obj:`str`

    :param collection_address: Optional. Address of the collection to which the NFT belongs; omitted if unknown
    :type collection_address: :obj:`str`

    :param index: Index of the NFT among all NFTs from the collection as a decimal number
    :type index: :obj:`str`

    :param name: Name of the NFT
    :type name: :obj:`str`

    :param description: Description of the NFT
    :type description: :obj:`str`

    :param attributes: Optional. Attributes of the NFT
    :type attributes: :obj:`list` of :class:`tgram.types.TonNftAttribute`

    :param gift: Optional. The unique gift corresponding to the NFT
    :type gift: :class:`tgram.types.UniqueGift`

    :return: Instance of the class
    :rtype: :class:`tgram.types.TonNft`
    """

    def __init__(
        self,
        address: "str | None" = None,
        collection_address: "str | None" = None,
        index: "str | None" = None,
        name: "str | None" = None,
        description: "str | None" = None,
        attributes: list["tgram.types.TonNftAttribute"] | None = None,
        gift: "tgram.types.UniqueGift" = None,
        me: "tgram.TgBot" = None,
        json: "dict | None" = None,
    ):
        super().__init__(me=me, json=json)
        self.address = address
        self.collection_address = collection_address
        self.index = index
        self.name = name
        self.description = description
        self.attributes = attributes
        self.gift = gift

    @staticmethod
    def _parse(
        me: "tgram.TgBot" = None, d: dict | None = None, force: bool | None = None
    ) -> Optional["tgram.types.TonNft"]:
        return (
            TonNft(
                me=me,
                json=d,
                address=d.get("address"),
                collection_address=d.get("collection_address"),
                index=d.get("index"),
                name=d.get("name"),
                description=d.get("description"),
                attributes=[
                    tgram.types.TonNftAttribute._parse(me=me, d=i)
                    for i in d.get("attributes")
                ]
                if d.get("attributes")
                else None,
                gift=tgram.types.UniqueGift._parse(me=me, d=d.get("gift")),
            )
            if d and (force or me and __class__.__name__ not in me._custom_types)
            else None
            if not d
            else Type_._custom_parse(
                __class__._parse(me=me, d=d, force=True),
                me._custom_types.get(__class__.__name__),
            )
        )
