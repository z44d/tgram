from typing import Optional

import tgram
from tgram.utils import widget_query_type_parse

from .type_ import Type_


class SharedWidgetQuery(Type_):
    """
    This object represents an incoming query from a forwarded message with a shared widget created by the bot.
    Use answerWidgetQuery to answer the query. Each user can send at most 5 queries per 5 seconds to the bot
    from all its widgets.

    Telegram Documentation: https://core.telegram.org/bots/api#sharedwidgetquery

    :param id: Unique identifier for this query
    :type id: :obj:`str`

    :param from_user: Sender
    :type from_user: :class:`tgram.types.User`

    :param type: Type of the query
    :type type: :class:`tgram.types.WidgetQueryType`

    :param data: Data of the query, 1-64 bytes
    :type data: :obj:`str`

    :param widget_id: Unique identifier of the shared widget, which sent the query
    :type widget_id: :obj:`str`

    :return: Instance of the class
    :rtype: :class:`tgram.types.SharedWidgetQuery`
    """

    def __init__(
        self,
        id: "str | None" = None,
        from_user: "tgram.types.User" = None,
        type: "tgram.types.WidgetQueryType" = None,
        data: "str | None" = None,
        widget_id: "str | None" = None,
        me: "tgram.TgBot" = None,
        json: "dict | None" = None,
    ):
        super().__init__(me=me, json=json)
        self.id = id
        self.from_user = from_user
        self.type = type
        self.data = data
        self.widget_id = widget_id

    @staticmethod
    def _parse(
        me: "tgram.TgBot" = None, d: dict | None = None, force: bool | None = None
    ) -> Optional["tgram.types.SharedWidgetQuery"]:
        return (
            SharedWidgetQuery(
                me=me,
                json=d,
                id=d.get("id"),
                from_user=tgram.types.User._parse(me=me, d=d.get("from")),
                type=widget_query_type_parse(d.get("type"), me),
                data=d.get("data"),
                widget_id=d.get("widget_id"),
            )
            if d and (force or me and __class__.__name__ not in me._custom_types)
            else None
            if not d
            else Type_._custom_parse(
                __class__._parse(me=me, d=d, force=True),
                me._custom_types.get(__class__.__name__),
            )
        )
