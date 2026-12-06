import tgram
from tgram.types import MessageEntity, ParseMode


class VerifyUser:
    async def verify_user(
        self: "tgram.TgBot",
        user_id: int,
        custom_description: str | None = None,
        custom_description_parse_mode: ParseMode = None,
        custom_description_entities: list[MessageEntity] | None = None,
    ) -> bool:
        """
        Verifies a user on behalf of the organization which is represented by the bot. Returns True on success.
        Telegram documentation: https://core.telegram.org/bots/api#verifyuser

        :param user_id: Unique identifier of the target user
        :type user_id: :obj:`int`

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
            "verifyUser",
            user_id=user_id,
            custom_description=custom_description,
            custom_description_parse_mode=custom_description_parse_mode,
            custom_description_entities=custom_description_entities,
        )
        return result.get("result", {})
