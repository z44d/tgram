#🔧 delete_business_account_gift

**Deletes a regular gift owned by a managed business account without receiving Telegram Stars for it.**

##⚙️ Parameters

- **`business_connection_id`** (**`str`** ): **Unique identifier of the business connection**
- **`owned_gift_id`** (**`str`** ): **Unique identifier of the regular gift that should be deleted**

##📲 Returns

#### `bool`

##📀 Examples

-🪫 **Required Parameters**

```python
await bot.delete_business_account_gift(
    business_connection_id=your_business_connection_id_here,
    owned_gift_id=your_owned_gift_id_here
)
```
