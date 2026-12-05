from typing import Optional

import tgram
from tgram.utils import widget_query_type_parse

from .type_ import Type_


class WidgetQuery(Type_):
    """
    This object represents an incoming query from a widget in a message sent by the bot or via the bot.
    Use answerWidgetQuery to answer the query. Each user can send at most 5 queries per 5 seconds to the bot
    from all its widgets.

    Telegram Documentation: https://core.telegram.org/bots/api#widgetquery

    :param id: Unique identifier for this query
    :type id: :obj:`str`

    :param from_user: Sender
    :type from_user: :class:`tgram.types.User`

    :param chat: Optional. Chat with the message containing the widget; omitted if the widget is in an
        inline message
    :type chat: :class:`tgram.types.Chat`

    :param message_id: Optional. Identifier of the message containing the widget; omitted if the widget is
        in an inline message
    :type message_id: :obj:`int`

    :param inline_message_id: Optional. Identifier of the inline message containing the widget
    :type inline_message_id: :obj:`str`

    :param chat_instance: Global identifier, uniquely corresponding to the chat to which the message with
        the widget was sent
    :type chat_instance: :obj:`str`

    :param chat_type: Optional. For widgets in inline messages, type of the chat to which the message was
        sent. Can be either “sender” for a private chat with the inline query sender, “private”, “group”,
        “supergroup”, or “channel”.
    :type chat_type: :obj:`str`

    :param type: Type of the query
    :type type: :class:`tgram.types.WidgetQueryType`

    :param data: Data of the query, 1-64 bytes
    :type data: :obj:`str`

    :param widget_id: Optional. Unique identifier of the shared widget, which sent the query;
        omitted if the widget isn't shared
    :type widget_id: :obj:`str`

    :return: Instance of the class
    :rtype: :class:`tgram.types.WidgetQuery`
    """

    def __init__(
        self,
        id: "str | None" = None,
        from_user: "tgram.types.User" = None,
        chat: "tgram.types.Chat" = None,
        message_id: "int | None" = None,
        inline_message_id: "str | None" = None,
        chat_instance: "str | None" = None,
        chat_type: "str | None" = None,
        type: "tgram.types.WidgetQueryType" = None,
        data: "str | None" = None,
        widget_id: "str | None" = None,
        me: "tgram.TgBot" = None,
        json: "dict | None" = None,
    ):
        super().__init__(me=me, json=json)
        self.id = id
        self.from_user = from_user
        self.chat = chat
        self.message_id = message_id
        self.inline_message_id = inline_message_id
        self.chat_instance = chat_instance
        self.chat_type = chat_type
        self.type = type
        self.data = data
        self.widget_id = widget_id

    @staticmethod
    def _parse(
        me: "tgram.TgBot" = None, d: dict | None = None, force: bool | None = None
    ) -> Optional["tgram.types.WidgetQuery"]:
        return (
            WidgetQuery(
                me=me,
                json=d,
                id=d.get("id"),
                from_user=tgram.types.User._parse(me=me, d=d.get("from")),
                chat=tgram.types.Chat._parse(me=me, d=d.get("chat")),
                message_id=d.get("message_id"),
                inline_message_id=d.get("inline_message_id"),
                chat_instance=d.get("chat_instance"),
                chat_type=d.get("chat_type"),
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
