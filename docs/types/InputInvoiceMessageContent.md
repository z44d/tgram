#🔮 InputInvoiceMessageContent

**Represents the content of an invoice message to be sent as the result of an inline query.**

##⚙️ Properties

- **`title`** (**`str | None`** ): **Product name, 1-32 characters**
- **`description`** (**`str | None`** ): **Product description, 1-255 characters**
- **`payload`** (**`str | None`** ): **Bot-defined invoice payload, 1-128 bytes. This will not be displayed to the user, use for your
internal processes.**
- **`currency`** (**`str | None`** ): **Three-letter ISO 4217 currency code, see more on currencies**
- **`prices`** (**`LabeledPrice'] | None`** ): **Price breakdown, a JSON-serialized list of components (e.g. product price, tax, discount, delivery
cost, delivery tax, bonus, etc.)**
- **`provider_token`** (**`str | None`** ): **Payment provider token, obtained via @BotFather**
- **`max_tip_amount`** (**`int | None`** ): **Optional. The maximum accepted amount for tips in the smallest units of the currency
(integer, not float/double). For example, for a maximum tip of US$ 1.45 pass max_tip_amount = 145. See the exp
parameter in currencies.json, it shows the number of digits past the decimal point for each currency (2 for the
majority of currencies). Defaults to 0**
- **`suggested_tip_amounts`** (**`list['int'] | None`** ): **Optional. A JSON-serialized array of suggested amounts of tip in the smallest units
of the currency (integer, not float/double). At most 4 suggested tip amounts can be specified. The suggested tip
amounts must be positive, passed in a strictly increased order and must not exceed max_tip_amount.**
- **`provider_data`** (**`str | None`** ): **Optional. A JSON-serialized object for data about the invoice, which will be shared with the
payment provider. A detailed description of the required fields should be provided by the payment provider.**
- **`photo_url`** (**`str | None`** ): **Optional. URL of the product photo for the invoice. Can be a photo of the goods or a marketing image
for a service.**
- **`photo_size`** (**`int | None`** ): **Optional. Photo size in bytes**
- **`photo_width`** (**`int | None`** ): **Optional. Photo width**
- **`photo_height`** (**`int | None`** ): **Optional. Photo height**
- **`need_name`** (**`bool | None`** ): **Optional. Pass True, if you require the user's full name to complete the order**
- **`need_phone_number`** (**`bool | None`** ): **Optional. Pass True, if you require the user's phone number to complete the order**
- **`need_email`** (**`bool | None`** ): **Optional. Pass True, if you require the user's email address to complete the order**
- **`need_shipping_address`** (**`bool | None`** ): **Optional. Pass True, if you require the user's shipping address to complete the
order**
- **`send_phone_number_to_provider`** (**`bool | None`** ): **Optional. Pass True, if the user's phone number should be sent to provider**
- **`send_email_to_provider`** (**`bool | None`** ): **Optional. Pass True, if the user's email address should be sent to provider**
- **`is_flexible`** (**`bool | None`** ): **Optional. Pass True, if the final price depends on the shipping method**
