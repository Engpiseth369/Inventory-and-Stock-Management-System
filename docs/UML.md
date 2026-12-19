# UML Class Diagram

```mermaid
classDiagram
    class BaseEntity {
        <<abstract>>
        #_id
        +id
        +to_row()*
        +get_info()*
    }
    class Product {
        +FIELDS$
        -_name
        -_category
        -_price
        -_quantity
        -_supplier_id
        -_min_stock
        +add_stock(amount)
        +remove_stock(amount)
        +stock_value()
        +is_low_stock()
        +get_status()
        +from_row(row)$
        +is_valid_price(price)$
    }
    class PerishableProduct {
        -_expiry_date
        +is_expired()
        +get_status()
    }
    class Supplier {
        -_name
        -_phone
        -_email
        -_address
        +from_row(row)$
    }
    class Transaction {
        <<abstract>>
        -_product_id
        -_quantity
        -_unit_price
        -_date
        -_party
        +total_amount()
        +get_type()*
        +from_row(row)$
    }
    class Purchase {
        +get_type()
        +get_info()
    }
    class Sale {
        +get_type()
        +get_info()
    }
    class FileHandler {
        -_folder
        +read_csv(filename)
        +write_csv(filename, fields, rows)
    }
    class Inventory {
        -_products
        -_suppliers
        -_purchases
        -_sales
        +add_product()
        +update_product()
        +delete_product()
        +record_purchase()
        +record_sale()
        +generate_stock_report()
        +load_all()
        +save_all()
    }
    BaseEntity <|-- Product
    BaseEntity <|-- Supplier
    BaseEntity <|-- Transaction
    Product <|-- PerishableProduct
    Transaction <|-- Purchase
    Transaction <|-- Sale
    Inventory *-- Product : has many
    Inventory *-- Supplier : has many
    Inventory *-- Purchase : has many
    Inventory *-- Sale : has many
    Inventory *-- FileHandler : has one
    Product --> Supplier : supplier_id
    Transaction --> Product : product_id
```

`*` = abstract method, `$` = class/static method, `-` = private/protected, `*--` = composition, `<|--` = inheritance.
