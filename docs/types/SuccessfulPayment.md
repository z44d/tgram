#🔮 SuccessfulPayment

**This object contains basic information about a successful payment.**

##⚙️ Properties

- **`currency`** (**`str | None`** ): **Three-letter ISO 4217 currency code**
- **`total_amount`** (**`int | None`** ): **Total price in the smallest units of the currency (integer, not float/double). For example,
for a price of US$ 1.45 pass amount = 145. See the exp parameter in currencies.json, it shows the number of digits past
the decimal point for each currency (2 for the majority of currencies).**
- **`invoice_payload`** (**`str | None`** ): **Bot specified invoice payload**
- **`subscription_expiration_date`** (**`int | None`** )
- **`is_recurring`** (**`bool | None`** )
- **`is_first_recurring`** (**`bool | None`** )
- **`telegram_payment_charge_id`** (**`str | None`** ): **Telegram payment identifier**
- **`provider_payment_charge_id`** (**`str | None`** ): **Provider payment identifier**
- **`shipping_option_id`** (**`str | None`** ): **Optional. Identifier of the shipping option chosen by the user**
- **`order_info`** (**[OrderInfo](OrderInfo.md)** ): **Optional. Order information provided by the user**
