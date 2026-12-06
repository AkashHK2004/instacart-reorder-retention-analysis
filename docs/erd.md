# Entity Relationship Diagram (ERD)

## 1. Overview

The Instacart dataset contains six source tables.

The orders table connects customers to their individual orders. Order-product tables connect orders to purchased products. Product, aisle and department tables provide product classification details.

## 2. Tables and Keys

### orders

- Primary key: order_id
- Customer identifier: user_id
- Other columns: eval_set, order_number, order_dow, order_hour_of_day, days_since_prior_order

### order_products__prior

- Composite key: order_id + product_id
- Foreign key: order_id references orders.order_id
- Foreign key: product_id references products.product_id
- Other columns: add_to_cart_order, reordered

### order_products__train

- Composite key: order_id + product_id
- Foreign key: order_id references orders.order_id
- Foreign key: product_id references products.product_id
- Other columns: add_to_cart_order, reordered

### products

- Primary key: product_id
- Foreign key: aisle_id references aisles.aisle_id
- Foreign key: department_id references departments.department_id
- Other column: product_name

### aisles

- Primary key: aisle_id
- Other column: aisle

### departments

- Primary key: department_id
- Other column: department

## 3. Relationships

1. One customer (user_id) can have multiple orders.
2. One order can contain multiple products.
3. One product can appear in multiple orders.
4. One aisle can contain multiple products.
5. One department can contain multiple products.
6. Each order-product record references one order and one product.

## 4. Logical ERD

```mermaid
erDiagram
    ORDERS ||--o{ ORDER_PRODUCTS_PRIOR : contains
    ORDERS ||--o{ ORDER_PRODUCTS_TRAIN : contains
    PRODUCTS ||--o{ ORDER_PRODUCTS_PRIOR : appears_in
    PRODUCTS ||--o{ ORDER_PRODUCTS_TRAIN : appears_in
    AISLES ||--o{ PRODUCTS : classifies
    DEPARTMENTS ||--o{ PRODUCTS : classifies

    ORDERS {
        int order_id PK
        int user_id
        string eval_set
        int order_number
        int order_dow
        int order_hour_of_day
        float days_since_prior_order
    }

    ORDER_PRODUCTS_PRIOR {
        int order_id PK
        int product_id PK
        int add_to_cart_order
        int reordered
    }

    ORDER_PRODUCTS_TRAIN {
        int order_id PK
        int product_id PK
        int add_to_cart_order
        int reordered
    }

    PRODUCTS {
        int product_id PK
        string product_name
        int aisle_id FK
        int department_id FK
    }

    AISLES {
        int aisle_id PK
        string aisle
    }

    DEPARTMENTS {
        int department_id PK
        string department
    }
```

## 5. Important Modelling Notes

- There is no separate customer master table in the original dataset. Distinct user_id values identify customers.
- The prior and train order-product tables have the same structure but represent different evaluation sets.
- Test orders have no corresponding product basket file.
- The order-product relationship is many-to-many between orders and products, resolved through the two order-product tables.
- Composite keys shown above are expected logical keys; they must be verified during the data audit before enforcing database constraints.
