import tgram
from tgram.types import MessageEntity, ParseMode


class VerifyChat:
    async def verify_chat(
        self: "tgram.TgBot",
        chat_id: str | int,
        custom_description: str | None = None,
        custom_description_parse_mode: ParseMode = None,
        custom_description_entities: list[MessageEntity] | None = None,
    ) -> bool:
        """
        Verifies a chat on behalf of the organization which is represented by the bot. Returns True on success.
        Telegram documentation: https://core.telegram.org/bots/api#verifychat

        :param chat_id: Unique identifier for the target chat or username of the target channel (in the format @channelusername)
        :type chat_id: :obj:`int` or :obj:`str`

        :param custom_description: Custom description for the verification; 0-70 characters.
            Must be empty if the organization isn't allowed to provide a custom verification description.
        :type custom_description: :obj:`str`

        :param custom_description_parse_mode: Mode for parsing entities in the custom description.
            Only “text_link” entities are supported.
        :type custom_description_parse_mode: :obj:`str`

        :param custom_description_entities: A JSON-serialized list of special entities that appear in the custom
            description, which can be specified instead of custom_description_parse_mode.
            Only “text_link” entities are supported.
        :type custom_description_entities: :obj:`list` of :class:`tgram.types.MessageEntity`

        :return: True on success
        :rtype: :obj:`bool`
        """

        result = await self(
            "verifyChat",
            chat_id=chat_id,
            custom_description=custom_description,
            custom_description_parse_mode=custom_description_parse_mode,
            custom_description_entities=custom_description_entities,
        )
        return result.get("result", {})
