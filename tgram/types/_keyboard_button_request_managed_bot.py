from typing import Optional

import tgram

from .type_ import Type_


class KeyboardButtonRequestManagedBot(Type_):
    """
    This object defines the parameters for the creation of a managed bot. Information about the created bot will be
    shared with the bot using the update managed_bot and a Message with the field managed_bot_created.

    Telegram Documentation: https://core.telegram.org/bots/api#keyboardbuttonrequestmanagedbot

    :param request_id: Signed 32-bit identifier of the request. Must be unique within the message.
    :type request_id: :obj:`int`

    :param suggested_name: Optional. Suggested name for the bot
    :type suggested_name: :obj:`str`

    :param suggested_username: Optional. Suggested username for the bot. The username must end with “bot”. If the user
        creating the bot has a Telegram Premium subscription, then the username can also end with “agent”, “ai”,
        “app”, “game”, or “gay”; in this case, the username will be assigned to the bot as a secondary username,
        and a regular username ending with “bot” will be assigned to the bot automatically.
    :type suggested_username: :obj:`str`

    :return: Instance of the class
    :rtype: :class:`tgram.types.KeyboardButtonRequestManagedBot`
    """

    def __init__(
        self,
        request_id: "int | None" = None,
        suggested_name: "str | None" = None,
        suggested_username: "str | None" = None,
        me: "tgram.TgBot" = None,
        json: "dict | None" = None,
    ):
        super().__init__(me=me, json=json)
        self.request_id = request_id
        self.suggested_name = suggested_name
        self.suggested_username = suggested_username

    @staticmethod
    def _parse(
        me: "tgram.TgBot" = None, d: dict | None = None, force: bool | None = None
    ) -> Optional["tgram.types.KeyboardButtonRequestManagedBot"]:
        return (
            KeyboardButtonRequestManagedBot(
                me=me,
                json=d,
                request_id=d.get("request_id"),
                suggested_name=d.get("suggested_name"),
                suggested_username=d.get("suggested_username"),
            )
            if d and (force or me and __class__.__name__ not in me._custom_types)
            else None
            if not d
            else Type_._custom_parse(
                __class__._parse(me=me, d=d, force=True),
                me._custom_types.get(__class__.__name__),
            )
        )
