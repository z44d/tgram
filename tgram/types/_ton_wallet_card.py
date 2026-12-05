from typing import Optional

import tgram

from .type_ import Type_


class TonWalletCard(Type_):
    """
    This object describes a TON wallet card, which is shown on the profile page of a user to everyone.

    Telegram documentation: https://core.telegram.org/bots/api#tonwalletcard

    :param address: Address of the wallet
    :type address: :obj:`str`

    :param amount: Balance of the wallet, in the smallest units of the cryptocurrency, as a decimal number
    :type amount: :obj:`str`

    :param stickers: Stickers placed on the card
    :type stickers: :obj:`list` of :class:`tgram.types.TonWalletCardSticker`

    :param background_nft_address: Optional. Address of the NFT of one of the stickers, whose colors must be used for
        the card background; omitted if the default background must be used
    :type background_nft_address: :obj:`str`

    :return: Instance of the class
    :rtype: :class:`tgram.types.TonWalletCard`
    """

    def __init__(
        self,
        address: "str | None" = None,
        amount: "str | None" = None,
        stickers: list["tgram.types.TonWalletCardSticker"] | None = None,
        background_nft_address: "str | None" = None,
        me: "tgram.TgBot" = None,
        json: "dict | None" = None,
    ):
        super().__init__(me=me, json=json)
        self.address = address
        self.amount = amount
        self.stickers = stickers
        self.background_nft_address = background_nft_address

    @staticmethod
    def _parse(
        me: "tgram.TgBot" = None, d: dict | None = None, force: bool | None = None
    ) -> Optional["tgram.types.TonWalletCard"]:
        return (
            TonWalletCard(
                me=me,
                json=d,
                address=d.get("address"),
                amount=d.get("amount"),
                stickers=[
                    tgram.types.TonWalletCardSticker._parse(me=me, d=i)
                    for i in d.get("stickers")
                ]
                if d.get("stickers")
                else None,
                background_nft_address=d.get("background_nft_address"),
            )
            if d and (force or me and __class__.__name__ not in me._custom_types)
            else None
            if not d
            else Type_._custom_parse(
                __class__._parse(me=me, d=d, force=True),
                me._custom_types.get(__class__.__name__),
            )
        )
