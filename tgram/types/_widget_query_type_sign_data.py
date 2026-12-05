from typing import Optional

import tgram

from .type_ import Type_


class WidgetQueryTypeSignData(Type_):
    """
    The query contains data signed by a TON wallet of the user who sent the query. The data is signed for
    the domain bot<bot_id>, where <bot_id> is the identifier of the bot.

    Telegram Documentation: https://core.telegram.org/bots/api#widgetquerytypesigndata

    :param type: Type of the query, always “sign_data”
    :type type: :obj:`str`

    :param wallet: The wallet that signed the data
    :type wallet: :class:`tgram.types.WidgetQueryWallet`

    :param sign_data: JSON-serialized signed data
    :type sign_data: :obj:`str`

    :return: Instance of the class
    :rtype: :class:`tgram.types.WidgetQueryTypeSignData`
    """

    def __init__(
        self,
        type: "str | None" = None,
        wallet: "tgram.types.WidgetQueryWallet" = None,
        sign_data: "str | None" = None,
        me: "tgram.TgBot" = None,
        json: "dict | None" = None,
    ):
        super().__init__(me=me, json=json)
        self.type = type
        self.wallet = wallet
        self.sign_data = sign_data

    @staticmethod
    def _parse(
        me: "tgram.TgBot" = None, d: dict | None = None, force: bool | None = None
    ) -> Optional["tgram.types.WidgetQueryTypeSignData"]:
        return (
            WidgetQueryTypeSignData(
                me=me,
                json=d,
                type=d.get("type"),
                wallet=tgram.types.WidgetQueryWallet._parse(me=me, d=d.get("wallet")),
                sign_data=d.get("sign_data"),
            )
            if d and (force or me and __class__.__name__ not in me._custom_types)
            else None
            if not d
            else Type_._custom_parse(
                __class__._parse(me=me, d=d, force=True),
                me._custom_types.get(__class__.__name__),
            )
        )
