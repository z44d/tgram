from typing import Optional

import tgram

from .type_ import Type_


class TonWalletCardSticker(Type_):
    """
    This object describes a sticker on a TON wallet card.

    Telegram documentation: https://core.telegram.org/bots/api#tonwalletcardsticker

    :param position: Position of the sticker on the card
    :type position: :class:`tgram.types.StoryAreaPosition`

    :param nft: The NFT shown as the sticker
    :type nft: :class:`tgram.types.TonNft`

    :return: Instance of the class
    :rtype: :class:`tgram.types.TonWalletCardSticker`
    """

    def __init__(
        self,
        position: "tgram.types.StoryAreaPosition" = None,
        nft: "tgram.types.TonNft" = None,
        me: "tgram.TgBot" = None,
        json: "dict | None" = None,
    ):
        super().__init__(me=me, json=json)
        self.position = position
        self.nft = nft

    @staticmethod
    def _parse(
        me: "tgram.TgBot" = None, d: dict | None = None, force: bool | None = None
    ) -> Optional["tgram.types.TonWalletCardSticker"]:
        return (
            TonWalletCardSticker(
                me=me,
                json=d,
                position=tgram.types.StoryAreaPosition._parse(
                    me=me, d=d.get("position")
                ),
                nft=tgram.types.TonNft._parse(me=me, d=d.get("nft")),
            )
            if d and (force or me and __class__.__name__ not in me._custom_types)
            else None
            if not d
            else Type_._custom_parse(
                __class__._parse(me=me, d=d, force=True),
                me._custom_types.get(__class__.__name__),
            )
        )
