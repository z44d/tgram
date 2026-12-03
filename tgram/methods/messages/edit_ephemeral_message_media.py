import tgram
from tgram.types import InlineKeyboardMarkup, InputMedia, Message
from tgram.utils import convert_input_media, convert_to_inline_keyboard_markup


class EditEphemeralMessageMedia:
    async def edit_ephemeral_message_media(
        self: "tgram.TgBot",
        chat_id: int | str,
        receiver_user_id: int,
        ephemeral_message_id: int,
        media: InputMedia,
        reply_markup: InlineKeyboardMarkup = None,
    ) -> Message | bool:
        """
        Use this method to edit the media of an ephemeral message. Note that it is not guaranteed that the user
        will receive the message edit event, especially if they are offline. On success, True is returned.

        Telegram documentation: https://core.telegram.org/bots/api#editephemeralmessagemedia

        :param chat_id: Unique identifier for the target chat or username of the target supergroup in the format @username
        :type chat_id: :obj:`int` or :obj:`str`

        :param receiver_user_id: Identifier of the user who received the message
        :type receiver_user_id: :obj:`int`

        :param ephemeral_message_id: Identifier of the ephemeral message to edit
        :type ephemeral_message_id: :obj:`int`

        :param media: A JSON-serialized object for the new media content of the message
        :type media: :class:`tgram.types.InputMedia`

        :param reply_markup: A JSON-serialized object for an inline keyboard
        :type reply_markup: :class:`tgram.types.InlineKeyboardMarkup`

        :return: On success, True is returned.
        :rtype: :obj:`bool`
        """
        converted, file = convert_input_media([media])
        result = await self(
            "editEphemeralMessageMedia",
            chat_id=chat_id,
            receiver_user_id=receiver_user_id,
            ephemeral_message_id=ephemeral_message_id,
            media=converted[0],
            reply_markup=convert_to_inline_keyboard_markup(reply_markup)
            if isinstance(reply_markup, list)
            else reply_markup,
            **file,
        )
        parsed = result.get("result", {})
        return Message._parse(me=self, d=parsed) if isinstance(parsed, dict) else parsed
