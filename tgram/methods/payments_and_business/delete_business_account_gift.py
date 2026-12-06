import tgram


class DeleteBusinessAccountGift:
    async def delete_business_account_gift(
        self: "tgram.TgBot",
        business_connection_id: str,
        owned_gift_id: str,
    ) -> bool:
        """
        Deletes a regular gift owned by a managed business account without receiving Telegram Stars for it.
        Requires the can_convert_gifts_to_stars business bot right. The gift can be deleted only if it isn't limited
        (the field total_count of the Gift is omitted) and wasn't refunded. Returns True on success.

        Telegram documentation: https://core.telegram.org/bots/api#deletebusinessaccountgift

        :param business_connection_id: Unique identifier of the business connection
        :type business_connection_id: :obj:`str`

        :param owned_gift_id: Unique identifier of the regular gift that should be deleted
        :type owned_gift_id: :obj:`str`

        :return: On success, True is returned.
        :rtype: :obj:`bool`
        """
        result = await self(
            "deleteBusinessAccountGift",
            business_connection_id=business_connection_id,
            owned_gift_id=owned_gift_id,
        )
        return result.get("result", {})
