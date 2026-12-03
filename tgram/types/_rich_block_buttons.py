from typing import Optional

import tgram

from .type_ import Type_


class RichBlockButtons(Type_):
    """
    A block containing a list of buttons that are shown in one row, corresponding to the custom HTML tag
    `<tg-button-row>`.

    Telegram Documentation: https://core.telegram.org/bots/api#richblockbuttons

    :param type: Type of the rich block, always "buttons"
    :type type: :obj:`str`

    :param buttons: The buttons
    :type buttons: :obj:`list` of :class:`tgram.types.RichMessageButton`

    :param align: Optional. Horizontal alignment of the buttons. Currently, must be one of "left", "center", or "right"
    :type align: :obj:`str`

    :return: Instance of the class
    :rtype: :class:`tgram.types.RichBlockButtons`
    """

    def __init__(
        self,
        type: "str" = "buttons",
        buttons: list["tgram.types.RichMessageButton"] | None = None,
        align: "str | None" = None,
        me: "tgram.TgBot" = None,
        json: "dict | None" = None,
    ):
        super().__init__(me=me, json=json)
        self.type = type
        self.buttons = buttons
        self.align = align

    @staticmethod
    def _parse(
        me: "tgram.TgBot" = None, d: dict | None = None, force: bool | None = None
    ) -> Optional["tgram.types.RichBlockButtons"]:
        return (
            RichBlockButtons(
                me=me,
                json=d,
                type=d.get("type"),
                buttons=[
                    tgram.types.RichMessageButton._parse(me=me, d=i)
                    for i in d.get("buttons")
                ]
                if d.get("buttons")
                else None,
                align=d.get("align"),
            )
            if d and (force or me and __class__.__name__ not in me._custom_types)
            else None
            if not d
            else Type_._custom_parse(
                __class__._parse(me=me, d=d, force=True),
                me._custom_types.get(__class__.__name__),
            )
        )
