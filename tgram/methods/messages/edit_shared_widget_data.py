import tgram


class EditSharedWidgetData:
    async def edit_shared_widget_data(
        self: "tgram.TgBot",
        widget_id: str,
        public_data: str,
        cache_time: int | None = None,
    ) -> bool:
        """
        Use this method to edit public data of a shared widget created by the bot. A shared widget can be edited
        at most once per second. On success, True is returned.

        Telegram documentation: https://core.telegram.org/bots/api#editsharedwidgetdata

        :param widget_id: Unique identifier of the shared widget
        :type widget_id: :obj:`str`

        :param public_data: New public data of the widget, 0-1024 bytes; pass an empty string to remove the public data
        :type public_data: :obj:`str`

        :param cache_time: The maximum amount of time in seconds that the public data of the widget may be cached
            client-side; 5-3600. If omitted, then the current value is kept, which is 30 by default.
        :type cache_time: :obj:`int`

        :return: On success, True is returned.
        :rtype: :obj:`bool`
        """
        result = await self(
            "editSharedWidgetData",
            widget_id=widget_id,
            public_data=public_data,
            cache_time=cache_time,
        )
        return result.get("result", {})
