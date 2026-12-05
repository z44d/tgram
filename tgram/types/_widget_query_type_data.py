from typing import Optional

import tgram

from .type_ import Type_


class WidgetQueryTypeData(Type_):
    """
    The query contains data for the bot.

    Telegram Documentation: https://core.telegram.org/bots/api#widgetquerytypedata

    :param type: Type of the query, always “data”
    :type type: :obj:`str`

    :param wallet_card: Optional. TON wallet card of the user who sent the query, if it was sent to the bot
        along with the query
    :type wallet_card: :class:`tgram.types.TonWalletCard`

    :return: Instance of the class
    :rtype: :class:`tgram.types.WidgetQueryTypeData`
    """

    def __init__(
        self,
        type: "str | None" = None,
        wallet_card: "tgram.types.TonWalletCard" = None,
        me: "tgram.TgBot" = None,
        json: "dict | None" = None,
    ):
        super().__init__(me=me, json=json)
        self.type = type
        self.wallet_card = wallet_card

    @staticmethod
    def _parse(
        me: "tgram.TgBot" = None, d: dict | None = None, force: bool | None = None
    ) -> Optional["tgram.types.WidgetQueryTypeData"]:
        return (
            WidgetQueryTypeData(
                me=me,
                json=d,
                type=d.get("type"),
                wallet_card=tgram.types.TonWalletCard._parse(
                    me=me, d=d.get("wallet_card")
                )
                if d.get("wallet_card")
                else None,
            )
            if d and (force or me and __class__.__name__ not in me._custom_types)
            else None
            if not d
            else Type_._custom_parse(
                __class__._parse(me=me, d=d, force=True),
                me._custom_types.get(__class__.__name__),
            )
        )
