CREATE TABLE sale_items (
    id         Serial2,
    sale_id    Int16,
    depot_id   Int16,
    product_id Int16,
    quantity   Uint16,

    PRIMARY KEY(id)
);
