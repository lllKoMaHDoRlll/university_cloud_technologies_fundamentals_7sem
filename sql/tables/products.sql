CREATE TABLE products (
    id               Serial2,
    supplier_id      Int16,
    name             Utf8,
    measurement_unit Utf8,
    price            Float,

    PRIMARY KEY(id)
);
