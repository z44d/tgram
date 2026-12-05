import tgram


class AnswerWidgetQuery:
    async def answer_widget_query(
        self: "tgram.TgBot",
        widget_query_id: str,
        data: str | None = None,
    ) -> bool:
        """
        Use this method to send an answer to a query from a widget. The query must be answered within 15 seconds.
        The answer is received only by the widget that sent the query and doesn't change data of the widget;
        use editMessageWidgetData or editSharedWidgetData to change it.

        Telegram documentation: https://core.telegram.org/bots/api#answerwidgetquery

        :param widget_query_id: Unique identifier for the query to be answered
        :type widget_query_id: :obj:`str`

        :param data: Data to be returned to the widget, 0-1024 bytes
        :type data: :obj:`str`

        :return: On success, True is returned.
        :rtype: :obj:`bool`
        """
        result = await self(
            "answerWidgetQuery",
            widget_query_id=widget_query_id,
            data=data,
        )
        return result.get("result", {})
